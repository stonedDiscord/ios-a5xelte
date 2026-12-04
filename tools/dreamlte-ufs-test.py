#!/usr/bin/env python3
"""Execute actual S8 UFS transport and GPT parser with modeled DMA/MMIO."""
import pathlib
import re
import subprocess
import sys
import tempfile

source = pathlib.Path(sys.argv[1]).read_text()


def function(name):
    match = re.search(r'\b' + name + r'\([^;{}]*\)\s*\{', source)
    assert match, name
    end = source.index('{', match.start()) + 1
    depth = 1
    while depth:
        depth += (source[end] == '{') - (source[end] == '}')
        end += 1
    return source[match.start():end].replace('__builtin_arm_dsb(0xf)', '(void)0').replace('bzero(', 'test_bzero(')


prefix = r'''
#include <assert.h>
#include <stdint.h>
#include <stddef.h>
#include <stdbool.h>
#include <string.h>
#include <errno.h>
#include <limits.h>
#include <stdio.h>
#ifndef __unused
#define __unused __attribute__((unused))
#endif
#define MIN(a,b) ((a)<(b)?(a):(b))
#define test_bzero(p,n) memset(p,0,n)
#define THREAD_UNINT 0
#define TIMEOUT_URGENCY_SYS_CRITICAL 0
#define THREAD_WAITING 1
#define THREAD_CONTINUE_NULL 0
typedef uintptr_t vm_offset_t;
typedef void *event_t;
#define NSEC_PER_SEC 1000000000ull
#define NSEC_PER_USEC 1000ull
static uint64_t clock_now;
static void nanoseconds_to_absolutetime(uint64_t a, uint64_t *b) { *b=a; }
static uint64_t mach_absolute_time(void) { return clock_now+=1000000000ull; }
static int ml_get_interrupts_enabled(void) { return 0; }
static int ml_at_interrupt_context(void) { return 0; }
static int get_preemption_level(void) { return 0; }
static int assert_wait_deadline_with_leeway(event_t e,int a,int b,uint64_t c,int d) {
    (void)e;(void)a;(void)b;(void)c;(void)d; return 0;
}
static void thread_block(int x) { (void)x; }
static void delay(unsigned x) { (void)x; }
static void dma_sync(unsigned a,unsigned b) { (void)a;(void)b; }
static void dma_clean(unsigned a,unsigned b) { (void)a;(void)b; }
'''
defines = '\n'.join(line for line in source.splitlines() if line.startswith('#define '))
structs = source[source.index('struct utrd {'):source.index('static LCK_GRP_DECLARE')]
structs = re.sub(r'\bdev_t\b', 'unsigned', structs)
program = prefix + defines + '\n' + structs + r'''
static uint8_t memory[DMA_SIZE];
static uint8_t disk[4 * UFS_BLOCK];
static uint32_t regs[0x1300 / 4];
static uint32_t unipro[0x8000 / 4];
static unsigned exit_no_cmd, exit_no_async, exit_cnf, exit_ind, exit_uic_error;
static uint32_t mib[0x5000];
static unsigned connection_model, set_calls, set_fault, set_timeout, set_ignore;
static unsigned startup_calls, startup_no_device, get_calls, get_timeout, get_error;
static unsigned active_calls;
static unsigned mg_calls, mg_bad, mg_busy, mg_fault_at, mg_sequence[1600];
static unsigned doorbells, timeout_mode, fail_ocs, fail_upiu, fail_tag;
static unsigned bad_list, writes, hce_timeout, post_hcs, uic_timeout, uic_error, reset_prdt;
static uint32_t ufs_rd(uint32_t off) { assert(off<sizeof(regs)); return regs[off/4]; }
static void ufs_wr(uint32_t off,uint32_t value) {
    assert(off<sizeof(regs)); ++writes;
    if (bad_list && off==REG_UTRLBA) return;
    if (off==REG_IS) { regs[off/4]&=~value; return; }
    regs[off/4]=value;
    if (off==REG_HCE) {
        assert(value==1); regs[off/4]=hce_timeout?0:1;
        regs[REG_HCS/4]=post_hcs; if(reset_prdt) regs[VS_RXPRDT_ENTRY_SIZE/4]=0; return;
    }
    if (off==REG_UICCMD) {
        if(value==2) {
            assert(connection_model && su.connect && su.link_started);
            unsigned attr=regs[REG_UICARG1/4]>>16;
            static const unsigned order[]={0x4020,0x3000,0x3001,0x4021,0x4022,0x4025,0x4023,0x4020};
            static const unsigned values[]={0,0,1,1,0,6,0,1};
            assert(set_calls<8 && attr==order[set_calls]);
            assert(regs[REG_UICARG3/4]==values[set_calls] && !regs[REG_UICARG2/4]);
            ++set_calls;
            if(set_timeout!=set_calls) regs[REG_IS/4]|=1u<<10;
            regs[REG_UICARG2/4]=set_fault==set_calls?1:0;
            if(set_fault!=set_calls && set_ignore!=set_calls) mib[attr]=regs[REG_UICARG3/4];
            return;
        }
        if(value==1) {
            unsigned attr=regs[REG_UICARG1/4]>>16;
            assert(!(regs[REG_UICARG1/4]&0xffff) && !regs[REG_UICARG3/4]);
            assert(attr==0x3000 || attr==0x3001 || (attr>=0x4020 && attr<=0x4025) ||
                   attr==0x1571 || attr==0x1561 || attr==0x1581);
            ++get_calls;
            if(!get_timeout) regs[REG_IS/4]|=1u<<10;
            regs[REG_UICARG2/4]=get_error;regs[REG_UICARG3/4]=connection_model?mib[attr]:attr^0x8895;
            return;
        }
        assert((value==0x16 || value==0x18) && !regs[REG_UICARG1/4] && !regs[REG_UICARG3/4]);
        if(value==0x18) {
            if(!exit_no_cmd) regs[REG_IS/4]|=1u<<10;
            if(!exit_no_async) regs[REG_IS/4]|=1u<<5;
            if(exit_uic_error) regs[REG_IS/4]|=1u<<2;
            unipro[UNIP_EXIT_CNF/4]=exit_cnf;unipro[UNIP_EXIT_IND/4]=exit_ind;
            /* Standard result registers are intentionally wrong: rev4 quirk. */
            regs[REG_UICARG2/4]=0xff;
            return;
        }
        ++startup_calls;
        if(!uic_timeout) {
            regs[REG_IS/4]|=1u<<10; regs[REG_UICARG2/4]=0xff;
            unipro[0x7854/4]=uic_error;
            if(!uic_error) regs[REG_HCS/4]=startup_no_device?0xe:0xf;
        }
        return;
    }
    if (off!=REG_UTRLDBR) return;
    ++doorbells;
    assert(value==1);
    struct utrd *t=(void *)(memory+DMA_UTRL);
    struct ucd *u=(void *)(memory+DMA_UCD);
    assert(t->ucdba==(uint32_t)(su.dma_pa+DMA_UCD) && !t->ucdbau);
    assert(t->resp==(512u<<16|512u));
    if((t->dw0>>28)==2) {
        assert(su.devinit);
        assert(!(regs[VS_UTRL_NEXUS_TYPE/4]&1));
        assert(t->dw0==((2u<<28)|(1u<<24)) && !t->prdt);
        unsigned op=u->cmd[12];
        assert(op==0 || op==5 || op==6);
        uint8_t expected[512]={0};
        if(op) { expected[0]=0x16;expected[5]=op==5?1:0x81;expected[12]=op;expected[13]=1; }
        assert(!memcmp(expected,u->cmd,sizeof(expected)));
        assert(mg_calls<1600);mg_sequence[mg_calls++]=op;
        if(timeout_mode) return;
        unsigned bad=(!mg_fault_at || mg_fault_at==mg_calls)?mg_bad:0;
        t->dw2=bad==1?1:0;
        u->resp[0]=bad==2?0xff:op?0x36:0x20;
        u->resp[3]=bad==3?1:0;
        u->resp[6]=bad==4?1:0;
        if(op) { u->resp[12]=op;u->resp[13]=bad==5?2:1;u->resp[23]=mg_busy?1:0; }
        regs[REG_UTRLDBR/4]=0;return;
    }
    assert(regs[VS_UTRL_NEXUS_TYPE/4]&1);
    assert((t->dw0>>28)==0); /* Samsung UTP_CMD_TYPE_SCSI. */
    assert(u->cmd[0]==1 && u->cmd[2]==su.lun && u->cmd[3]==0 && su.tag==0);
    assert(u->cmd[16]==0x00 || u->cmd[16]==0x28 || u->cmd[16]==0x2a || u->cmd[16]==0x35 || u->cmd[16]==0x1b);
    if(u->cmd[16]==0x1b) {
        const uint8_t expected[6]={0x1b,0,0,0,0x10,0};
        assert(su.activate && su.lun==0xd0 && !memcmp(u->cmd+16,expected,6));++active_calls;
    }
    uint32_t len=(uint32_t)u->cmd[12]<<24 | (uint32_t)u->cmd[13]<<16 |
                 (uint32_t)u->cmd[14]<<8 | u->cmd[15];
    bool out=u->cmd[16]==0x2a;
    assert((t->dw0& (3u<<25))== (len?(out?1u:2u)<<25:0));
    if(out || u->cmd[16]==0x35) assert(su.writable && su.ready && su.lun==0);
    if(out) assert(u->cmd[17]==8); /* FUA required. */
    if (len) {
        assert(u->cmd[1]==(out?0x20:0x40));
        unsigned n=(len+4095)/4096;
        assert(t->prdt==(1024u<<16 | n*16));
        for(unsigned i=0;i<n;i++) {
            assert(u->prdt[i].addr_lo==su.dma_pa+DMA_BOUNCE+4096*i);
            assert(!u->prdt[i].addr_hi && !u->prdt[i].rsvd);
            assert(u->prdt[i].dbc==MIN(4096,len-4096*i)-1);
        }
        uint8_t *c=&u->cmd[16];
        uint32_t lba=(uint32_t)c[2]<<24 | (uint32_t)c[3]<<16 | (uint32_t)c[4]<<8 | c[5];
        assert(len==(((unsigned)c[7]<<8)|c[8])*4096);
        if(out) {
            assert(lba>=1318784 && (uint64_t)lba+len/4096<=1318784+14296064);
        } else if(lba<4 && len<=sizeof(disk)-lba*4096)
            memcpy(memory+DMA_BOUNCE,disk+lba*4096,len);
    } else assert(!u->cmd[1] && !t->prdt);
    if (timeout_mode) return;
    t->dw2=fail_ocs?1:0;
    u->resp[0]=fail_upiu?0:0x21;
    u->resp[3]=fail_tag?su.tag+1:su.tag;
    regs[REG_UTRLDBR/4]=0;
}
'''
program += '\nstatic uint32_t\n' + function('ufs_unipro_rd')
program += '\nstatic void\n' + function('ufs_link_diag')
program += '\nstatic int\n' + function('ufs_wake_link')
program += '\nstatic bool\n' + function('ufs_write_range')
# Include the actual diagnostic wrapper and transport together. The wrapper's
# caller identity is modeled; all transport guards and DMA behavior remain real.
if re.search(r'\bufs_scsi_impl\(', source):
    observer = re.search(r'static struct \{[^}]*\} ufs_observe;', source)
    assert observer, 'missing UFS diagnostic state'
    program += '\n' + observer.group(0) + '\n'
    program += 'static void *current_thread(void) { return (void *)(uintptr_t)1; }\n'
    program += 'static unsigned proc_selfpid(void) { return 7; }\n'
    program += '\nstatic int\n' + function('ufs_scsi_impl')
program += '\nstatic int\n' + function('ufs_scsi')
program += '\nstatic int\n' + function('ufs_dev_cmd')
program += '\nstatic int\n' + function('ufs_init_device')
program += '\nstatic int\n' + function('ufs_activate_device')
program += '\nstatic int\n' + function('ufs_read_blocks')
program += '\nstatic int\n' + function('ufs_find_partition')
program += '\nstatic int\n' + function('ufs_start_link')
program += '\nstatic int\n' + function('ufs_transport_diag')
program += '\nstatic int\n' + function('ufs_connection_attr')
program += '\nstatic int\n' + function('ufs_connect_transport')
program += '\nstatic int\n' + function('ufs_enable_host')
program += '\nstatic int\n' + function('ufs_take_over_host')
program += '\nstatic int\n' + function('ufs_write_blocks')
program += '\nstatic int\n' + function('ufs_sync_cache')
program += r'''
static void reset(void) {
    memset(&su,0,sizeof(su)); memset(memory,0,sizeof(memory)); memset(regs,0,sizeof(regs));
    memset(mib,0,sizeof(mib));mib[0x4025]=6;connection_model=set_calls=set_fault=set_timeout=set_ignore=0;
    su.dma=(uintptr_t)memory; su.dma_pa=0x94000000;
    su.unipro=(uintptr_t)unipro;memset(unipro,0,sizeof(unipro));
    exit_no_cmd=exit_no_async=exit_cnf=exit_uic_error=0;exit_ind=1;startup_calls=startup_no_device=get_calls=get_timeout=get_error=0;
    mg_calls=mg_bad=mg_busy=mg_fault_at=0;memset(mg_sequence,0,sizeof(mg_sequence));
    clock_now=0; doorbells=0;active_calls=0; writes=0; timeout_mode=fail_ocs=fail_upiu=fail_tag=bad_list=0;
    regs[VS_TXPRDT_ENTRY_SIZE/4]=0x8000000c; regs[VS_RXPRDT_ENTRY_SIZE/4]=12;
    regs[REG_HCE/4]=1; regs[REG_HCS/4]=3;
    hce_timeout=uic_timeout=uic_error=reset_prdt=0;post_hcs=0xf;regs[REG_VER/4]=0x210;
}
static void gpt(uint64_t first,uint64_t blocks) {
    memset(disk,0,sizeof(disk)); memcpy(disk+4096,"EFI PART",8);
    uint64_t table=2; uint32_t count=32,sz=128;
    memcpy(disk+4096+72,&table,8); memcpy(disk+4096+80,&count,4); memcpy(disk+4096+84,&sz,4);
    uint8_t *e=disk+8192; uint64_t last=first+blocks-1;
    memcpy(e+32,&first,8); memcpy(e+40,&last,8);
    const char *name="USERDATA"; for(unsigned i=0;name[i];i++) e[56+2*i]=name[i];
}
int main(void) {
    reset(); assert(ufs_dev_cmd(0,NULL)==EIO && !doorbells);
    reset();su.devinit=true;su.lun=1;assert(ufs_dev_cmd(0,NULL)==EIO && !doorbells);
    reset();su.devinit=true;regs[REG_UTRLDBR/4]=1;assert(ufs_dev_cmd(0,NULL)==EBUSY && !doorbells);
    reset();su.devinit=true;
    for(unsigned op=1;op<256;op++) if(op!=5 && op!=6) assert(ufs_dev_cmd(op,NULL)==EROFS && !doorbells);
    assert(!ufs_init_device() && mg_calls==3);
    assert(mg_sequence[0]==0 && mg_sequence[1]==6 && mg_sequence[2]==5);
    for(unsigned bad=1;bad<=5;bad++) {
        reset();su.devinit=true;mg_bad=bad;
        assert(ufs_dev_cmd(5,NULL)==EIO && mg_calls==1);
    }
    { uint8_t tur[6]={0}; assert(!ufs_scsi(tur,6,0,false)); }
    for(unsigned stage=1;stage<=3;stage++) {
        reset();su.devinit=true;mg_bad=1;mg_fault_at=stage;
        assert(ufs_init_device()==EIO && mg_calls==stage);
    }
    reset();su.devinit=true;timeout_mode=1;
    assert(ufs_init_device()==ETIMEDOUT && su.failed && mg_calls==1);
    assert(ufs_dev_cmd(5,NULL)==EIO && mg_calls==1);
    reset();su.devinit=true;mg_busy=1;
    assert(ufs_init_device()==EBUSY && mg_calls>=3 && mg_calls<=1502);
    uint8_t tur[6]={0}, other[16]={0x2a};
    reset(); assert(!ufs_take_over_host());
    assert(regs[REG_UTRLBA/4]==0x94000000 && !regs[REG_UTRLBAU/4]);
    for(unsigned n=1;n<=256;n++) { assert(!ufs_read_blocks(100,n)); }
    assert(!ufs_scsi(tur,6,0,false));
    unsigned before=doorbells;
    assert(ufs_scsi(other,10,4096,true)==EROFS);
    for(unsigned op=0;op<256;op++) {
        if(op==0 || op==0x28) continue;
        other[0]=op; assert(ufs_scsi(other,10,0,false)==EROFS);
    }
    assert(ufs_scsi(tur,17,0,false)==EROFS && ufs_scsi(tur,0,0,false)==EROFS);
    assert(ufs_read_blocks(0,0)==EINVAL && ufs_read_blocks(0,257)==EINVAL);
    assert(ufs_read_blocks(UINT32_MAX,2)==EINVAL);
    assert(ufs_write_blocks(1318784,1)==EROFS && doorbells==before);
    for(unsigned fault=1;fault<=3;fault++) {
        reset(); fail_ocs=fault==1; fail_upiu=fault==2; fail_tag=fault==3;
        assert(ufs_scsi(tur,6,0,false)==EIO);
    }
    reset(); timeout_mode=1; assert(ufs_scsi(tur,6,0,false)==ETIMEDOUT);
    before=doorbells; assert(su.failed && regs[REG_UTRLCLR/4]==1);
    assert(ufs_read_blocks(0,1)==EIO && doorbells==before);
    for(unsigned fault=1;fault<=5;fault++) {
        reset();
        if(fault==1) regs[VS_TXPRDT_ENTRY_SIZE/4]=0;
        if(fault==2) regs[REG_HCE/4]=0;
        if(fault==3) regs[REG_HCS/4]=0;
        if(fault==4) regs[REG_UTRLDBR/4]=1;
        if(fault==5) bad_list=1;
        assert(ufs_take_over_host()!=0 && !doorbells);
        if(fault<5) assert(!writes);
    }
    reset();su.enable=true;regs[REG_HCE/4]=0;regs[REG_HCS/4]=0xf;
    assert(!ufs_take_over_host() && !doorbells && regs[REG_HCE/4]==1);
    reset();su.enable=true;regs[REG_HCE/4]=0;regs[REG_HCS/4]=0xf;hce_timeout=1;
    assert(ufs_take_over_host()==ETIMEDOUT && !doorbells && writes==1);
    reset();su.enable=true;regs[REG_HCE/4]=0;regs[REG_HCS/4]=0xf;post_hcs=0xe;
    assert(!ufs_take_over_host() && regs[REG_UICCMD/4]==0x16 && !doorbells);
    for(unsigned fault=1;fault<=5;fault++) {
        reset();su.enable=true;regs[REG_HCE/4]=0;regs[REG_HCS/4]=0xf;post_hcs=0xe;
        if(fault==1) uic_timeout=1;
        if(fault==2) uic_error=1;
        if(fault==3) post_hcs=0;
        if(fault==4) regs[REG_UTMRLDBR/4]=1;
        if(fault==5) regs[REG_VER/4]=0x200;
        assert(ufs_take_over_host()!=0 && !doorbells);
        if(fault>=4) assert(!writes);
    }
    reset();su.enable=true;regs[REG_HCE/4]=0;regs[REG_HCS/4]=0xf;reset_prdt=1;
    assert(ufs_take_over_host()==ENXIO && !doorbells);
    for(unsigned initial_hce=0;initial_hce<=1;initial_hce++) {
        reset();su.startup=true;su.enable=true;
        regs[REG_HCE/4]=initial_hce;regs[REG_HCS/4]=0xf;
        assert(!ufs_take_over_host() && su.link_started && startup_calls==1 && !doorbells && get_calls==10);
    }
    reset();su.startup=true;su.enable=true;regs[REG_HCE/4]=0;regs[REG_HCS/4]=0xf;post_hcs=0xe;
    assert(!ufs_take_over_host() && su.link_started && startup_calls==1 && !doorbells && get_calls==10);
    reset();su.startup=true;regs[REG_HCS/4]=0xf;get_timeout=1;
    assert(ufs_take_over_host()==ETIMEDOUT && !doorbells && get_calls==1);
    reset();su.startup=true;regs[REG_HCS/4]=0xf;get_error=1;
    assert(!ufs_take_over_host() && !doorbells && get_calls==10);
    for(unsigned fault=1;fault<=7;fault++) {
        reset();su.startup=true;regs[REG_HCS/4]=0xf;
        if(fault==1) { uic_timeout=1;regs[REG_IS/4]=1u<<10; }
        if(fault==2) uic_error=1;
        if(fault==3) startup_no_device=1;
        if(fault==4) regs[VS_CLKSTOP/4]=1;
        if(fault==5) regs[REG_HCS/4]=7;
        if(fault==6) regs[REG_UTMRLDBR/4]=1;
        if(fault==7) su.unipro=0;
        assert(ufs_take_over_host()!=0 && !su.link_started && !doorbells);
        if(fault>=4) assert(!writes && !startup_calls);
    }
    reset();su.wake=true;regs[REG_HCS/4]=0xf;
    regs[REG_IS/4]=(1u<<10)|(1u<<5)|(1u<<2); /* stale flags must be cleared */
    assert(!ufs_take_over_host() && !doorbells && regs[REG_UICCMD/4]==0x18);
    assert(!(regs[REG_IS/4]&((1u<<10)|(1u<<5)|(1u<<2))));
    for(unsigned fault=1;fault<=9;fault++) {
        reset();su.wake=true;regs[REG_HCS/4]=0xf;
        if(fault==1) exit_no_cmd=1;
        if(fault==2) exit_no_async=1;
        if(fault==3) exit_cnf=1;
        if(fault==4) exit_ind=0;
        if(fault==5) exit_uic_error=1;
        if(fault==6) regs[VS_CLKSTOP/4]=1;
        if(fault==7) regs[REG_HCS/4]=7;
        if(fault==8) regs[REG_UTMRLDBR/4]=1;
        if(fault==9) su.unipro=0;
        assert(ufs_take_over_host()!=0 && !doorbells);
        if(fault>=6) assert(!writes);
        if(fault==1 || fault==2) assert(clock_now==0); /* bounded delay polls */
    }
    reset();connection_model=1;su.connect=su.startup=true;regs[REG_HCS/4]=0xf;
    assert(!ufs_take_over_host() && set_calls==8 && !doorbells);
    assert(mib[0x3001]==1 && mib[0x4020]==1 && mib[0x4021]==1 && mib[0x4025]==6);
    reset();connection_model=1;su.connect=su.startup=true;regs[REG_HCS/4]=0xf;
    mib[0x3001]=mib[0x4020]=mib[0x4021]=1;
    assert(!ufs_take_over_host() && !set_calls && !doorbells);
    const unsigned attrs[]={0x3000,0x3001,0x4020,0x4021,0x4022,0x4023,0x4025};
    for(unsigned i=0;i<7;i++) {
        reset();connection_model=1;su.connect=su.startup=true;regs[REG_HCS/4]=0xf;
        mib[attrs[i]]=9;assert(ufs_take_over_host()==ENXIO && !set_calls && !doorbells);
    }
    for(unsigned i=1;i<=8;i++) {
        reset();connection_model=1;su.connect=su.startup=true;regs[REG_HCS/4]=0xf;set_fault=i;
        assert(ufs_take_over_host()==EIO && set_calls==i && !doorbells);
        reset();connection_model=1;su.connect=su.startup=true;regs[REG_HCS/4]=0xf;set_timeout=i;
        assert(ufs_take_over_host()==ETIMEDOUT && set_calls==i && !doorbells);
    }
    for(unsigned i=3;i<=4;i++) {
        reset();connection_model=1;su.connect=su.startup=true;regs[REG_HCS/4]=0xf;set_ignore=i;
        assert(ufs_take_over_host()==EIO && set_calls==8 && !doorbells);
    }
    reset();connection_model=1;su.link_started=true;regs[REG_HCS/4]=0xf;
    uint32_t invalid=2;before=writes;
    assert(ufs_connection_attr(0x1571,true,&invalid)==EINVAL);
    assert(ufs_connection_attr(0x4020,true,&invalid)==EINVAL);
    assert(ufs_connection_attr(0x3000,true,&invalid)==EINVAL && before==writes);
    reset();su.activate=true;assert(!ufs_activate_device() && su.lun==0 && active_calls==1 && doorbells==2);
    reset();su.activate=true;timeout_mode=1;
    assert(ufs_activate_device()==ETIMEDOUT && su.failed && su.lun==0 && doorbells==1 && !active_calls);
    reset();su.activate=true;fail_ocs=1;
    assert(ufs_activate_device()==EIO && su.lun==0 && doorbells==6 && active_calls==3);
    reset();assert(ufs_activate_device()==EIO && !doorbells && su.lun==0);
    uint8_t active[6]={0x1b,0,0,0,0x10,0};
    reset();su.activate=true;
    assert(ufs_scsi(active,6,0,false)==EROFS && !doorbells); /* wrong LUN */
    su.lun=0xd0;su.activate=false;
    assert(ufs_scsi(active,6,0,false)==EROFS && !doorbells); /* no opt-in */
    su.activate=true;
    assert(ufs_scsi(active,6,0,true)==EROFS && !doorbells);
    assert(ufs_scsi(active,6,4096,false)==EROFS && !doorbells);
    assert(ufs_scsi(active,5,0,false)==EROFS && !doorbells);
    assert(ufs_scsi(active,7,0,false)==EROFS && !doorbells);
    for(unsigned pos=0;pos<6;pos++) {
        uint8_t bad[6];memcpy(bad,active,6);bad[pos]^=0x80;
        assert(ufs_scsi(bad,6,0,false)==EROFS && !doorbells);
    }
    assert(!ufs_scsi(active,6,0,false) && active_calls==1);
    reset();su.writable=true;su.ready=true;su.first_block=1318784;su.nblocks=14296064;
    for(unsigned n=1;n<=256;n++) assert(!ufs_write_blocks(1318784,n));
    assert(!ufs_write_blocks(1318784+14296064-1,1));
    assert(!ufs_sync_cache());
    unsigned writes_before=doorbells;
    assert(ufs_write_blocks(0,1)==EROFS);
    assert(ufs_write_blocks(1318783,1)==EROFS);
    assert(ufs_write_blocks(1318784,0)==EROFS);
    assert(ufs_write_blocks(1318784,257)==EROFS);
    assert(ufs_write_blocks(1318784+14296064-1,2)==EROFS);
    assert(ufs_write_blocks(1318784+14296064,1)==EROFS);
    assert(ufs_write_blocks(UINT64_MAX,1)==EROFS && doorbells==writes_before);
    uint8_t wcdb[10]={0x2a,8,0,0x14,0x1f,0x80,0,0,1,0};
    assert(!ufs_scsi(wcdb,10,4096,true));writes_before=doorbells;
    for(unsigned pos=0;pos<10;pos++) {
        if(pos>=2 && pos<=5)continue;
        uint8_t bad[10];memcpy(bad,wcdb,10);bad[pos]^=0x80;
        assert(ufs_scsi(bad,10,4096,true)==EROFS);
    }
    assert(ufs_scsi(wcdb,10,8192,true)==EROFS);
    assert(ufs_scsi(wcdb,10,4096,false)==EROFS);
    assert(ufs_scsi(wcdb,9,4096,true)==EROFS);
    for(unsigned field=0;field<5;field++) {
        if(field==0)su.ready=false;
        if(field==1)su.writable=false;
        if(field==2)su.lun=1;
        if(field==3)su.first_block++;
        if(field==4)su.nblocks++;
        assert(ufs_write_blocks(1318784,1)==EROFS);
        assert(ufs_scsi(wcdb,10,4096,true)==EROFS);
        assert(ufs_sync_cache()==EROFS);
        su.ready=su.writable=true;su.lun=0;su.first_block=1318784;su.nblocks=14296064;
    }
    assert(doorbells==writes_before);
    timeout_mode=1; assert(ufs_write_blocks(1318784,1)==ETIMEDOUT && su.failed);
    writes_before=doorbells;
    assert(ufs_write_blocks(1318784,1)==EROFS && doorbells==writes_before);
    reset(); gpt(1318784,14296064); assert(!ufs_find_partition("USERDATA"));
    assert(su.first_block==1318784 && su.nblocks==14296064);
    for(unsigned delta=1;delta<20;delta++) {
        reset(); gpt(1318784+delta,14296064); assert(ufs_find_partition("USERDATA")==ENXIO);
        reset(); gpt(1318784,14296064+delta); assert(ufs_find_partition("USERDATA")==ENXIO);
    }
    reset();gpt(1318784,14296064);assert(ufs_find_partition("BOOT")==ENOENT);
    reset();gpt(1318784,14296064);uint32_t huge=UINT32_MAX;memcpy(disk+4096+80,&huge,4);
    assert(ufs_find_partition("USERDATA")==ENXIO);
    reset();gpt(1318784,14296064);disk[4096]=0;assert(ufs_find_partition("USERDATA")==ENXIO);
    puts("PASS: actual UFS DMA/PRDT, default read-only and guarded USERDATA FUA writes/flush, response faults, timeout lockout, host preflight, device ACTIVE allowlist/timeout/LUN restore, slot0 tags, bounded fDeviceInit management, local connection setup/readback, DME GET, direct-result link startup/Hibern8 exit and GPT bounds");
}
'''
with tempfile.TemporaryDirectory() as directory:
    path = pathlib.Path(directory)
    (path / 'test.c').write_text(program)
    subprocess.run(['cc', '-std=c11', '-Wall', '-Wextra', '-Werror',
                    str(path / 'test.c'), '-o', str(path / 'test')], check=True)
    result = subprocess.run([str(path / 'test')], check=True, capture_output=True, text=True)
    print(result.stdout.splitlines()[-1])
