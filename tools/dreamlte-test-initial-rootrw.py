#!/usr/bin/env python3
"""Exercise actual 0276 early-root write gates; no device access."""
from pathlib import Path
import subprocess
import tempfile

root = Path(__file__).resolve().parent.parent
patch = (root/'xnu/dreamlte/0276-dreamlte-container-initial-rootrw.patch').read_text()
body = '\n'.join(line[1:] for line in patch.splitlines()
                 if line.startswith('+') and not line.startswith('+++'))
header = r'''
#include <assert.h>
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#define DREAMLTE 1
#define MNT_RDONLY 1
struct mount {unsigned mnt_flag;};
struct filesystem {const char *vfc_name;};
char rootdevice[20]="ufsroot0";
static uint32_t opts[3];static unsigned present,logs;
static bool PE_parse_boot_argn(const char *key,void *out,unsigned n){assert(n==4);unsigned i=!strcmp(key,"rootrw")?0:!strcmp(key,"ufsrw")?1:2;*(uint32_t*)out=opts[i];return !!(present&(1u<<i));}
static int report(const char *fmt,...){(void)fmt;logs++;return 0;}
#define printf report
static void trial(struct mount *mp,struct filesystem *vfsp){
'''
checks = r'''
}
#undef printf
int main(void){
 unsigned cases=0;
 for(unsigned a=0;a<3;a++)for(unsigned b=0;b<3;b++)for(unsigned c=0;c<3;c++)
 for(present=0;present<8;present++)for(unsigned device=0;device<2;device++)for(unsigned fs=0;fs<2;fs++){
  opts[0]=a;opts[1]=b;opts[2]=c;logs=0;
  strcpy(rootdevice,device?"other":"ufsroot0");
  struct filesystem type={fs?"apfs":"hfs"};struct mount mp={0x101};
  trial(&mp,&type);
  bool allow=a==1&&b==1&&c==1&&present==7&&!device&&!fs;
  assert(mp.mnt_flag==(allow?0x100u:0x101u));assert(logs==(unsigned)allow);cases++;
 }
 printf("DREAMLTE actual 0276 initial-rootrw gates: %u missing/invalid opts, device/fs combinations and unrelated flag preservation PASS\n",cases);
}
'''
with tempfile.TemporaryDirectory(prefix='dreamlte-rootrw-test-') as directory:
    d = Path(directory)
    (d/'test.c').write_text(header+body+checks)
    subprocess.run(['cc','-std=c11','-Wall','-Wextra','-Werror',str(d/'test.c'),'-o',str(d/'test')],check=True)
    subprocess.run([str(d/'test')],check=True)
