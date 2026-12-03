#!/usr/bin/env python3
"""Exercise the actual 0275 provisioning helper with fake VFS operations.
No device writes; covers refusal, metadata preservation and vnode cleanup.
"""
from pathlib import Path
import subprocess
import tempfile

root = Path(__file__).resolve().parent.parent
patch = (root/'xnu/dreamlte/0275-dreamlte-container-skeleton.patch').read_text()
source = '\n'.join(line[1:] for line in patch.splitlines()
                   if line.startswith('+') and not line.startswith('+++'))
source = source[source.index('static int\ndreamlte_container_directory'):]
source = source[:source.index('\n#endif')]
header = r'''
#include <assert.h>
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <errno.h>
#define MNT_RDONLY 1
#define NULLVP NULL
#define VDIR 2
#define CREATE 1
#define OP_MKDIR 2
#define LOCKPARENT 4
#define NOFOLLOW 8
#define UIO_SYSSPACE 0
#define CAST_USER_ADDR_T(x) (x)
struct vtable {const char *vfc_name;};
struct mount {int mnt_flag;struct vtable *mnt_vtable;};
typedef struct mount *mount_t;
struct vnode {int type;mount_t mp;};
typedef struct vnode *vnode_t;
typedef void *vfs_context_t;
struct nameidata {vnode_t ni_dvp,ni_vp;int ni_cnd;};
struct vnode_attr {int va_type,va_mode,va_uid,va_gid;};
#define VATTR_INIT(p) memset(p,0,sizeof(*(p)))
#define VATTR_SET(p,key,value) ((p)->key=(value))
static struct vtable hfs={"hfs"};
static struct mount disk={0,&hfs},other={0,&hfs};
static struct vnode parent={VDIR,&disk},existing={VDIR,&disk};
static vnode_t rootvnode=&parent;
static const char *rootdevice="ufsroot0";
static int seed=1,rw=1,lookup_error,authorize_error,mkdir_error;
static bool present, seed_tree;
static unsigned lookups,makes,auths,releases,dones,logs;
static const char *fail_path;
static const char *active_path;
#define NDINIT(nd,a,b,flags,seg,path,ctx) do { \
 assert((flags)==(LOCKPARENT|NOFOLLOW));(void)(ctx);active_path=(path); \
 memset((nd),0,sizeof(*(nd))); } while(0)
static int namei(struct nameidata *nd){lookups++;if(lookup_error)return lookup_error;nd->ni_dvp=&parent;nd->ni_vp=(present||(seed_tree&&(!strcmp(active_path,"/private")||!strcmp(active_path,"/private/var"))))?&existing:NULL;return 0;}
static void nameidone(struct nameidata *nd){(void)nd;dones++;}
static void vnode_put(vnode_t vp){assert(vp);releases++;}
static mount_t vnode_mount(vnode_t vp){return vp->mp;}
static int vnode_vtype(vnode_t vp){return vp->type;}
static int vn_authorize_mkdir(vnode_t vp,int *c,struct vnode_attr *va,vfs_context_t ctx,void *unused){(void)vp;(void)c;(void)va;(void)ctx;(void)unused;auths++;return authorize_error;}
static int vn_mkdir(vnode_t dvp,vnode_t *vp,struct nameidata *nd,struct vnode_attr *va,vfs_context_t ctx){(void)dvp;(void)nd;(void)ctx;makes++;assert(va->va_type==VDIR&&va->va_mode==0755&&va->va_uid==0&&va->va_gid==0);if(mkdir_error)return mkdir_error;if(fail_path&&!strcmp(fail_path,active_path))return EIO;*vp=&existing;return 0;}
static vfs_context_t vfs_context_kernel(void){return NULL;}
static bool PE_parse_boot_argn(const char *key,void *out,unsigned n){assert(n==4);*(uint32_t*)out=!strcmp(key,"dreamlte_containers")?seed:rw;return true;}
static int report(const char *fmt,...){(void)fmt;logs++;return 0;}
#define printf report
'''
checks = r'''
#undef printf
static void reset(void){lookups=makes=auths=releases=dones=logs=0;lookup_error=authorize_error=mkdir_error=0;present=seed_tree=false;parent.mp=existing.mp=&disk;existing.type=VDIR;}
int main(void){
 reset();assert(!dreamlte_container_directory("/private/var/containers",true,&disk,NULL));assert(makes==1&&auths==1&&releases==2&&dones==1);
 reset();present=true;assert(!dreamlte_container_directory("/private",false,&disk,NULL));assert(!makes&&!auths&&releases==2&&dones==1);
 reset();present=true;existing.type=7;assert(dreamlte_container_directory("/private",false,&disk,NULL)==ENOTDIR);assert(!makes&&releases==2);
 reset();present=true;existing.mp=&other;assert(dreamlte_container_directory("/private",false,&disk,NULL)==EXDEV);assert(!makes&&releases==2);
 reset();parent.mp=&other;assert(dreamlte_container_directory("/private",true,&disk,NULL)==EXDEV);assert(!makes&&releases==1);
 reset();assert(dreamlte_container_directory("/private",false,&disk,NULL)==ENOENT);assert(!makes&&releases==1);
 reset();lookup_error=EIO;assert(dreamlte_container_directory("/private",true,&disk,NULL)==EIO);assert(!makes&&!releases&&!dones);
 reset();authorize_error=EACCES;assert(dreamlte_container_directory("/private",true,&disk,NULL)==EACCES);assert(!makes&&releases==1&&dones==1);
 reset();mkdir_error=ENOSPC;assert(dreamlte_container_directory("/private",true,&disk,NULL)==ENOSPC);assert(makes==1&&releases==1&&dones==1);
 reset();seed=0;dreamlte_container_seed();assert(!lookups);seed=1;
 reset();rw=0;dreamlte_container_seed();assert(!lookups);rw=1;
 reset();disk.mnt_flag=MNT_RDONLY;dreamlte_container_seed();assert(!lookups);disk.mnt_flag=0;
 reset();rootdevice="other";dreamlte_container_seed();assert(!lookups);rootdevice="ufsroot0";
 reset();hfs.vfc_name="apfs";dreamlte_container_seed();assert(!lookups);hfs.vfc_name="hfs";
 reset();present=true;dreamlte_container_seed();assert(lookups==9&&!makes&&releases==18);
 reset();dreamlte_container_seed();assert(lookups==1&&!makes); /* missing /private: stop */
 reset();seed_tree=true;dreamlte_container_seed();assert(lookups==9&&makes==7&&releases==18);
 reset();seed_tree=true;fail_path="/private/var/containers/Data";dreamlte_container_seed();assert(lookups==5&&makes==3&&releases==9);fail_path=NULL;
 printf("DREAMLTE actual 0275 helper: create, preserve, symlink/type/mount refusals, failures, cleanup and boot gates PASS\n");
}
'''
with tempfile.TemporaryDirectory(prefix='dreamlte-container-test-') as directory:
    d = Path(directory)
    (d/'test.c').write_text(header+source+checks)
    subprocess.run(['cc','-std=c11','-Wall','-Wextra','-Werror',str(d/'test.c'),'-o',str(d/'test')],check=True)
    subprocess.run([str(d/'test')],check=True)
