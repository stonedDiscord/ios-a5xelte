#!/usr/bin/env python3
"""Run actual named-profile helper with modeled user-memory faults."""
import pathlib
import re
import subprocess
import sys
import tempfile

source = pathlib.Path(sys.argv[1]).read_text()
match = re.search(r'dreamlte_sandbox_named_syscall\([^;{}]*\)\s*\{', source)
assert match
end = source.index('{', match.start()) + 1
depth = 1
while depth:
    depth += (source[end] == '{') - (source[end] == '}')
    end += 1
helper = 'static int\n' + source[match.start():end]
prefix = r'''
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <errno.h>
typedef uintptr_t user_addr_t;
struct proc { const char *name; };
static unsigned dreamlte_sandbox_disabled, dreamlte_sandbox_named;
static int input_fault, string_fault;
static int proc_pid(struct proc *p) { (void)p; return 38; }
static const char *caller;
static void proc_name(int pid,char *out,size_t n) {
    (void)pid; snprintf(out,n,"%s",caller);
}
static int copyin(user_addr_t from,void *to,size_t n) {
    if (!from || input_fault) return EFAULT;
    memcpy(to,(void *)from,n); return 0;
}
static int copyinstr(user_addr_t from,void *to,size_t n,size_t *len) {
    if (!from || string_fault) return EFAULT;
    size_t z=strnlen((const char *)from,n);
    if(z==n) return ENAMETOOLONG;
    memcpy(to,(void *)from,z+1); *len=z+1; return 0;
}
'''
tests = r'''
int main(void) {
    struct proc p={"tccd"}; caller=p.name;
    user_addr_t args[3]={(uintptr_t)"com.apple.tccd",0,0};
    user_addr_t a=(uintptr_t)args;
    assert(dreamlte_sandbox_named_syscall(&p,22,a)==ENOTSUP);
    dreamlte_sandbox_disabled=1;
    assert(dreamlte_sandbox_named_syscall(&p,22,a)==ENOTSUP);
    dreamlte_sandbox_named=1;
    assert(dreamlte_sandbox_named_syscall(&p,22,a)==0);
    assert(dreamlte_sandbox_named_syscall(&p,1,a)==0);
    caller="SpringBoard";
    assert(dreamlte_sandbox_named_syscall(&p,22,a)==ENOTSUP);
    caller="tccd";
    input_fault=1;
    assert(dreamlte_sandbox_named_syscall(&p,22,a)==EFAULT);
    input_fault=0; string_fault=1;
    assert(dreamlte_sandbox_named_syscall(&p,1,a)==EFAULT);
    string_fault=0; args[0]=0;
    assert(dreamlte_sandbox_named_syscall(&p,22,a)==EFAULT);
    args[0]=(uintptr_t)"com.apple.other";
    assert(dreamlte_sandbox_named_syscall(&p,22,a)==ENOENT);
    char longname[65]; memset(longname,'x',sizeof(longname));
    args[0]=(uintptr_t)longname;
    assert(dreamlte_sandbox_named_syscall(&p,22,a)==ENAMETOOLONG);
    args[0]=(uintptr_t)"com.apple.tccd"; args[1]=1;
    assert(dreamlte_sandbox_named_syscall(&p,1,a)==ENOTSUP);
    args[1]=0; args[2]=1;
    assert(dreamlte_sandbox_named_syscall(&p,1,a)==ENOTSUP);
    args[2]=0; dreamlte_sandbox_disabled=0;
    assert(dreamlte_sandbox_named_syscall(&p,1,a)==ENOTSUP);
    puts("PASS: opt-in gates, caller/profile scope, faults, bounds, parameters");
}
'''
with tempfile.TemporaryDirectory() as temp:
    root = pathlib.Path(temp)
    (root/'test.c').write_text(prefix+helper+tests)
    subprocess.run(['cc','-std=gnu11','-Wall','-Wextra','-Werror',str(root/'test.c'),'-o',str(root/'test')],check=True)
    subprocess.run([str(root/'test')],check=True)
