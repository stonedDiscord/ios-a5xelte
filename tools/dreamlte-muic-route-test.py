from pathlib import Path
import re, subprocess, sys, tempfile
source=Path(sys.argv[1]).read_text()
def function(name):
 m=re.search(r'\b'+name+r'\([^;{}]*\)\s*\{',source);assert m,name
 a=source.index('{',m.start())+1;b=a;depth=1
 while depth:
  depth+=(source[b]=='{')-(source[b]=='}');b+=1
 return source[m.start():b]
return_types={'dreamlte_muic_gpio_line':'void','dreamlte_muic_gpio_high':'bool','dreamlte_muic_gpio_clock_high':'int','dreamlte_muic_gpio_start':'int','dreamlte_muic_gpio_stop':'int','dreamlte_muic_gpio_send':'int','dreamlte_muic_gpio_receive':'int','dreamlte_muic_route_read':'int','dreamlte_muic_route_write':'int'}
names=['dreamlte_muic_gpio_line','dreamlte_muic_gpio_high','dreamlte_muic_gpio_clock_high','dreamlte_muic_gpio_start','dreamlte_muic_gpio_stop','dreamlte_muic_gpio_send','dreamlte_muic_gpio_receive','dreamlte_muic_route_read','dreamlte_muic_route_write']
src='\n'.join('static '+return_types[n]+'\n'+function(n) for n in names)
retry=function('dreamlte_usb_cold_attach_retry')
assert retry.index('dreamlte_muic_route_read(&route)') < retry.index('dreamlte_usb_session_off()')
assert retry.index('dreamlte_muic_route_write(0x89u)') > retry.index('dreamlte_usb_dp_pullup(true)')
assert 'MAX77865 CONTROL1 read %s value=%02x AP=%u CP=%u' in source
route_body=function('dreamlte_muic_route_read')
assert 'dreamlte_muic_gpio_send(0x4a)' in route_body
assert 'dreamlte_muic_gpio_send(0x19)' in route_body
assert 'dreamlte_muic_gpio_send(0x4b)' in route_body
assert 'dwc_wr(' not in route_body and 'DEPCMD' not in route_body
program=r'''
#include <stdint.h>
#include <stdbool.h>
#include <stdio.h>
#include <assert.h>
static uintptr_t dreamlte_muic_cmu=1, dreamlte_muic_gpio=2;
#define DREAMLTE_MUIC_SDA 6u
#define DREAMLTE_MUIC_SCL 7u
#define DREAMLTE_MUIC_PINS 0xc0u
#define DREAMLTE_MUIC_FUNCS 0xff000000u
static uint32_t con, latch, saved_con, saved_dat;
static unsigned starts, stops, rises, calls, writes, delays, fault, byte_count;
static unsigned byte_value, byte_bits, trace[8], nack, stretch_reads;
static uint8_t route;
static bool active, stuck_scl, stuck_sda, stick_on_release, writing;
static bool suppress_route_write;
static bool dreamlte_muic_gate_ready(uint32_t v) {return v==0x200000;}
static void delay(unsigned us) { delays+=us; assert(delays<100000); }
static bool output(unsigned pin) { return ((con>>(pin*4))&15)==1; }
static bool master_high(unsigned pin) {return !output(pin) || (latch&(1u<<pin));}
static bool sda(void) {
 if(stuck_sda || (fault==4 && active && rises==2)) return false;
 if(!master_high(6)) return false;
 if(active && writing && starts==1 && rises<=27 && rises%9==0)
   return nack==rises/9;
 if(active && writing && starts==2 && (rises==9 || rises==18))
   return nack==(3+rises/9);
 if(active && writing && starts==3 && rises==9) return nack==6;
 if(active && !writing && starts==1 && (rises==9 || rises==18))
   return nack==rises/9;
 if(active && !writing && starts==2 && rises==9) return nack==3;
 if(active && ((writing && starts==3 && rises>=10 && rises<=17) ||
     (!writing && starts==2 && rises>=10 && rises<=17)))
   return (route & (1u << (17-rises))) != 0;
 return true;
}
static uint32_t usb_rd(uintptr_t base, unsigned off) {
 calls++;
 if(base==1) {
  if(off==0x100) return fault==1?0xffffffffu:0x10;
  assert(off==0x2044||off==0x2028);
  return fault==2?0:0x200000;
 }
 assert(base==2);
 if(off==0xc0) return con;
 assert(off==0xc4);
 bool scl=master_high(7)&&!stuck_scl;
 if(scl && active && stretch_reads) { stretch_reads--; scl=false; }
 return (latch&~0xc0u)|(sda()?0x40u:0)|(scl?0x80u:0);
}
static void dreamlte_muic_gpio_write(unsigned off, uint32_t value) {
 writes++;
 if(off==0xc4) {
  assert((value&~0xc0u)==(saved_dat&~0xc0u));
  assert(!(value&0xc0u)||(!output(6)&&!output(7)));
  latch=value; return;
 }
 assert(off==0xc0 && (value&0xffffffu)==(saved_con&0xffffffu));
 if(fault==5 && !(value&0xff000000u)) return;
 unsigned old=con;
 bool old_scl=master_high(7), old_sda=master_high(6);
 con=value;
 if(fault==3 && active && !old_scl && master_high(7)) stuck_scl=true;
 if(stick_on_release && !(con&0xff000000u)) stuck_scl=true;
 assert(((con>>24)&15)<2 && ((con>>28)&15)<2);
 bool new_scl=master_high(7), new_sda=master_high(6);
 /* Restoring inherited outputs high is allowed only after STOP/release. */
 if((output(6)&&(latch&0x40))||(output(7)&&(latch&0x80)))
  assert(!active && !stuck_scl && !stuck_sda);
 if(old_scl && new_scl && old_sda && !new_sda) {
  starts++; rises=0; active=true; byte_value=byte_bits=0;
 }
 if(old_scl && new_scl && !old_sda && new_sda) {
  stops++; active=false;
 }
 if(!old_scl && new_scl && !stuck_scl && active) {
  rises++;
  if((starts==1 && rises<=(writing?27:18) && rises%9!=0)||
     (starts==2 && rises<=(writing?18:8)) ||
     (writing && starts==3 && rises<=8)) {
   byte_value=(byte_value<<1)|new_sda;
   if(++byte_bits==8) {
    assert(byte_count<8); trace[byte_count++]=byte_value;
    byte_bits=byte_value=0;
   }
  }
  if(writing && starts==1 && rises==27 && nack!=3 && !suppress_route_write) route=(uint8_t)trace[2];
  if(!writing && starts==2 && rises==18) assert(new_sda); /* final-byte NACK */
 }
 (void)old;
}
'''
program+=src+r'''
static void reset(void) {
 con=saved_con=0x110abcde; latch=saved_dat=0xc5;
 starts=stops=rises=calls=writes=delays=byte_count=0;
 byte_bits=byte_value=nack=stretch_reads=0; fault=0;
 active=stuck_scl=stuck_sda=stick_on_release=writing=suppress_route_write=false;
}
int main(void) {
 for(unsigned i=0;i<256;i++) {
  reset(); route=i; uint8_t value=0;
  assert(dreamlte_muic_route_read(&value)==0 && value==i);
  assert(starts==2 && stops==1 && byte_count==3);
  assert(trace[0]==0x4a && trace[1]==0x19 && trace[2]==0x4b);
  assert(con==saved_con && latch==saved_dat);
 }
 for(unsigned i=1;i<=3;i++) {
  reset(); nack=i; uint8_t value=0x55;
  assert(dreamlte_muic_route_read(&value)==-1 && value==0x55);
  assert(stops==1 && con==saved_con && latch==saved_dat);
 }
 for(unsigned old=0;old<256;old++) {
  reset(); route=old; writing=true;
  assert(dreamlte_muic_route_write(0x89)==0 && route==0x89);
  assert(starts==3 && stops==2 && byte_count==6);
  assert(trace[0]==0x4a && trace[1]==0x19 && trace[2]==0x89);
  assert(con==saved_con && latch==saved_dat);
 }
 for(unsigned i=1;i<=3;i++) {
  reset(); route=0; writing=true; nack=i;
  assert(dreamlte_muic_route_write(0x89)==-1 && route==0);
  assert(con==saved_con && latch==saved_dat);
 }
 reset(); route=0; writing=true; suppress_route_write=true;
 assert(dreamlte_muic_route_write(0x89)==-1 && route==0);
 assert(starts==3 && stops==2 && con==saved_con && latch==saved_dat);
 for(unsigned i=1;i<=2;i++) {
  reset(); fault=i; uint8_t value;
  assert(dreamlte_muic_route_read(&value)==-1 && !writes);
 }
 reset(); stuck_scl=true; uint8_t value;
 assert(dreamlte_muic_route_read(&value)==-1 && !starts);
 assert(!writes && con==saved_con); /* inherited busy bus refused */
 reset(); stuck_sda=true;
 assert(dreamlte_muic_route_read(&value)==-1 && !starts);
 assert(!writes && con==saved_con);
 reset(); fault=3; value=0x55;
 assert(dreamlte_muic_route_read(&value)==-1);
 assert((con&0xff000000)==0 && delays>=2000 && value==0x55);
 reset(); fault=5; value=0x55;
 assert(dreamlte_muic_route_read(&value)==-1 && value==0x55);
 assert(con==saved_con && latch==saved_dat && !starts);
 reset(); fault=4; value=0x55;
 assert(dreamlte_muic_route_read(&value)==-1 && value==0x55);
 assert(con==saved_con && latch==saved_dat && byte_count==0);
 reset(); route=0x89; stretch_reads=10;
 assert(dreamlte_muic_route_read(&value)==0 && value==0x89);
 assert(con==saved_con && latch==saved_dat);
 reset(); stick_on_release=true;
 assert(dreamlte_muic_route_read(&value)==-1 && !starts);
 assert((con&0xff000000)==0); /* stuck after ownership stays released */
 puts("PASS: all 256 route bytes, write/readback mismatch, wire sequencing, NACK faults, clock refusals and stuck-bus release");
}
'''
with tempfile.TemporaryDirectory() as d:
 c=Path(d)/'test.c'; exe=Path(d)/'test'; c.write_text(program)
 subprocess.run(['cc','-std=c11','-Wall','-Wextra','-Werror',str(c),'-o',str(exe)],check=True)
 subprocess.run([str(exe)],check=True)
