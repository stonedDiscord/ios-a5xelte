#!/usr/bin/env python3
"""Execute the session-off helper with register faults and preserved fields."""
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
    return re.sub(r'__asm__ volatile\("[^"\n]*" ::: "memory"\);', '',
                  source[match.start():end])

program = r'''
#include <stdint.h>
#include <stdio.h>
#include <assert.h>
typedef uintptr_t vm_offset_t;
static uint32_t regs[4];
static vm_offset_t dreamlte_phy;
static unsigned reads, fail_at;
static uint32_t usb_rd(vm_offset_t base, unsigned off) {
    assert(base == (uintptr_t)regs && (off == 4 || off == 8));
    uint32_t value = regs[off / 4];
    return ++reads == fail_at ? 0xffffffffu : value;
}
'''
program += 'static int\n' + function('dreamlte_usb_session_off') + r'''
int main(void) {
    assert(dreamlte_usb_session_off() == -1);
    dreamlte_phy = (uintptr_t)regs;
    for (unsigned i = 0; i < 65536; ++i) {
        uint32_t link = i * 2654435761u, utmi = ~link;
        if (link == 0xffffffffu || utmi == 0xffffffffu) continue;
        for (unsigned fault = 0; fault <= 4; ++fault) {
            regs[1] = link; regs[2] = utmi; reads = 0; fail_at = fault;
            int result = dreamlte_usb_session_off();
            if (fault) {
                assert(result == -1);
                assert(regs[1] == link && regs[2] == utmi);
            } else {
                assert(result == 0);
                assert(regs[1] == (link & ~0x180u));
                assert(regs[2] == ((utmi & ~0x600u) | 3u));
            }
        }
    }
}
'''
with tempfile.TemporaryDirectory() as directory:
    path = pathlib.Path(directory)
    (path / 'test.c').write_text(program)
    subprocess.run(['cc', '-std=c11', '-Wall', '-Wextra', '-Werror',
                    str(path / 'test.c'), '-o', str(path / 'test')], check=True)
    subprocess.run([str(path / 'test')], check=True, stdout=subprocess.DEVNULL)

retry = function('dreamlte_usb_cold_attach_retry')
assert retry.index('dreamlte_usb_session_off()') < retry.index('ud_sleep_ms(500)')
assert retry.index('ud_sleep_ms(500)') < retry.index('DCTL_CSFTRST')
assert retry.index('ud_sleep_ms(500)') < retry.index('dreamlte_usb_vbus()') < retry.index('dwc_wr(DCTL, DCTL_CSFTRST)')
assert retry.index('dreamlte_usb_vbus()') < retry.index('dreamlte_usb_retry_endpoints()')
print('PASS: session-off field preservation, four read faults/rollback, retry ordering')
