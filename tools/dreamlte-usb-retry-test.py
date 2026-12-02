#!/usr/bin/env python3
"""Execute the actual retry; reject PHY sleep during reset/rearm and failures."""
import pathlib,re,subprocess,sys,tempfile
s=pathlib.Path(sys.argv[1]).read_text()
m=re.search(r'\bdreamlte_usb_cold_attach_retry\(void\)\s*\{',s);assert m
b=s.index('{',m.start())+1;depth=1
while depth:
 depth+=(s[b]=='{')-(s[b]=='}');b+=1
body=re.sub(r'__asm__ volatile\("[^"\n]*" ::: "memory"\);','',s[m.start():b]).replace('bzero(', 'test_bzero(')
code=r'''
#include <stdint.h>
#include <stdbool.h>
#include <stdio.h>
#include <assert.h>
#include <string.h>
typedef uintptr_t vm_offset_t;
#define DCTL 0
#define DSTS 1
#define GEVNTADRLO 2
#define GEVNTADRHI 3
#define GEVNTSIZ 4
#define GEVNTCOUNT 5
#define DCFG 6
#define DEVTEN 7
#define DALEPENA 8
#define DCTL_RUN_STOP (1u<<31)
#define DCTL_CSFTRST (1u<<30)
#define DSTS_DEVCTRLHLT (1u<<22)
#define UD_EVT 0
#define UD_EVT_SIZE 4096
static uint32_t phy[32],regs[32];
static unsigned fail,step,powered,reset,endpoint,ran,order;
static unsigned route_read_order,session_off_order,pullup_on_order,route_write_order;
static bool off,dwelled;
static bool route_read_fail;
static uint8_t route_value;
static uintptr_t dreamlte_phy;
static char dma[4096];
static struct {uintptr_t dwc,dma; uint64_t dma_pa; unsigned evt_pos;} ud;
static void test_bzero(void *p,unsigned n){memset(p,0,n);}
static void awake(void){assert(!(phy[2]&3));}
static unsigned fault(void){return ++step==fail;}
static uint32_t usb_rd(uintptr_t base,unsigned offset){assert(base==dreamlte_phy);return phy[offset/4];}
static uint32_t dwc_rd(unsigned off){return regs[off];}
static void dwc_wr(unsigned off,uint32_t value){
 awake();
 if(off==DCTL && value==DCTL_CSFTRST){assert(dwelled&&powered);reset++;value=0;}
 if(off==DCTL && value==DCTL_RUN_STOP){assert(endpoint);ran++;}
 regs[off]=value;
}
static void delay(unsigned us){(void)us;}
static void ud_sleep_ms(unsigned ms){
 if(ms==500){assert(off && (phy[2]&3)==3);dwelled=true;}
 else {assert(ms==100);awake();}
}
static int dreamlte_muic_route_read(uint8_t *value){route_read_order=++order;if(route_read_fail)return -1;*value=route_value;return 0;}
static int dreamlte_muic_route_write(uint8_t value){route_write_order=++order;route_value=value;return 0;}
static int dreamlte_usb_dp_pullup(bool on){if(on)pullup_on_order=++order;return fault();}
static int dreamlte_usb_session_off(void){session_off_order=++order;if(fault())return -1;phy[2]|=3;off=true;return 0;}
static void dreamlte_usb_vbus(void){awake();assert(dwelled);phy[2]|=0x600;}
static int dreamlte_usb_phy_power_up(uintptr_t p){(void)p;awake();powered++;return fault();}
static int dreamlte_usb_pipe_config(uintptr_t p){(void)p;awake();assert(reset);return fault();}
static void dreamlte_usb_core_timing(uintptr_t p){(void)p;awake();}
static int dreamlte_usb_post_reset_wake(uintptr_t p){(void)p;awake();return fault();}
static int dreamlte_usb_retry_endpoints(void){awake();assert(reset);endpoint++;return fault();}
'''
code+='static void\n'+body+r'''
int main(void){
 for(fail=0;fail<10;fail++){
  memset(phy,0,sizeof(phy));memset(regs,0,sizeof(regs));
  step=powered=reset=endpoint=ran=order=0;off=dwelled=false;
  route_read_order=session_off_order=pullup_on_order=route_write_order=0;
  route_read_fail=false;route_value=0;
  dreamlte_phy=(uintptr_t)phy;ud.dma=(uintptr_t)dma;ud.dwc=1;ud.dma_pa=0x80000000;
  phy[2]=0x660;regs[DCTL]=DCTL_RUN_STOP;
  dreamlte_usb_cold_attach_retry();
  awake();
  assert(route_read_order);
  if(session_off_order)assert(route_read_order<session_off_order);
  assert(!route_write_order || route_write_order>pullup_on_order);
  if(!fail)assert(ran==1 && reset==1 && endpoint==1 && route_write_order);
 }
 route_read_fail=true;route_value=0;step=powered=reset=endpoint=ran=order=0;
 off=dwelled=false;route_read_order=session_off_order=pullup_on_order=route_write_order=0;
 dreamlte_phy=(uintptr_t)phy;ud.dma=(uintptr_t)dma;ud.dwc=1;ud.dma_pa=0x80000000;
 memset(phy,0,sizeof(phy));memset(regs,0,sizeof(regs));phy[2]=0x660;regs[DCTL]=DCTL_RUN_STOP;
 dreamlte_usb_cold_attach_retry();
 assert(route_read_order<session_off_order && !route_write_order);
 route_read_fail=false;route_value=0x89;step=powered=reset=endpoint=ran=order=0;
 off=dwelled=false;route_read_order=session_off_order=pullup_on_order=route_write_order=0;
 memset(phy,0,sizeof(phy));memset(regs,0,sizeof(regs));phy[2]=0x660;regs[DCTL]=DCTL_RUN_STOP;
 dreamlte_usb_cold_attach_retry();
 assert(route_read_order<session_off_order && !route_write_order);
 puts("PASS: actual retry wakes before power/reset/rearm and stays awake on injected helper failures");
}
'''
with tempfile.TemporaryDirectory() as d:
 p=pathlib.Path(d);(p/'t.c').write_text(code)
 subprocess.run(['cc','-std=c11','-Wall','-Wextra','-Werror',str(p/'t.c'),'-o',str(p/'t')],check=True)
 subprocess.run([str(p/'t')],check=True)
