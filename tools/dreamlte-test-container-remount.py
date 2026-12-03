#!/usr/bin/env python3
"""Check the actual 0277 successful-remount hook; no device access."""
from pathlib import Path
import subprocess
import tempfile
root = Path(__file__).resolve().parent.parent
patch = (root/'xnu/dreamlte/0277-dreamlte-container-after-root-remount.patch').read_text().split('+++ b/bsd/vfs/vfs_syscalls.c\n')[1]
body = '\n'.join(line[1:] for line in patch.splitlines() if line.startswith('+') and not line.startswith('+++'))
header = r'''
#include <assert.h>
#include <stdbool.h>
#include <stdio.h>
#define DREAMLTE 1
#define MNT_UPDATE 1
#define MNT_RDONLY 2
struct mount {unsigned mnt_flag;};
struct vnode {struct mount *v_mount;};
static struct mount mp;
static struct vnode root={&mp},other={&mp};
static struct vnode *rootvnode=&root;
static unsigned calls;
void dreamlte_container_seed(void){calls++;}
static void trial(int error,struct vnode *vp,unsigned flags){
'''
checks = r'''
}
int main(void){unsigned cases=0;
for(int error=0;error<2;error++)for(unsigned target=0;target<3;target++)
for(unsigned flags=0;flags<8;flags++)for(mp.mnt_flag=0;mp.mnt_flag<8;mp.mnt_flag++){
 calls=0;struct vnode *vp=target==0?&root:target==1?&other:NULL;
 trial(error,vp,flags);
 bool allow=!error&&target==0&&(flags&MNT_UPDATE)&&!(mp.mnt_flag&MNT_RDONLY);
 assert(calls==(unsigned)allow);cases++;
}
printf("DREAMLTE actual 0277 remount hook: %u success/error, root/other/null, update and readonly flag combinations PASS\n",cases);
}
'''
with tempfile.TemporaryDirectory(prefix='dreamlte-remount-test-') as directory:
 d=Path(directory);(d/'test.c').write_text(header+body+checks)
 subprocess.run(['cc','-std=c11','-Wall','-Wextra','-Werror',str(d/'test.c'),'-o',str(d/'test')],check=True)
 subprocess.run([str(d/'test')],check=True)
