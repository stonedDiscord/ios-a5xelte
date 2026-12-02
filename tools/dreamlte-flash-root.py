#!/usr/bin/env python3
"""Write a verified raw HFSX image to S8 USERDATA through existing TWRP.

Defaults to preflight only. --write replaces USERDATA contents. No recovery
installation, formatting, repartitioning, or boot-image replacement occurs.
Receipts and images belong in ignored local directories, never in git.
"""
import argparse
import gzip
import hashlib
import json
from pathlib import Path
import re
import subprocess
import tempfile
import time

DEV = '/dev/block/sda24'
BY_NAME = '/dev/block/platform/11120000.ufs/by-name/'
MIB = 1 << 20
CHUNK = 128 * MIB


def run(args, timeout=180):
    p = subprocess.run(args, capture_output=True, text=True, timeout=timeout)
    if p.returncode:
        raise RuntimeError(f'{args[0]} failed: {p.stdout}\n{p.stderr}')
    return p.stdout.strip()


def digest(text):
    value = text.split()[0] if text.split() else ''
    if not re.fullmatch('[0-9a-f]{64}', value):
        raise RuntimeError('Invalid device SHA-256 response')
    return value


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('image', type=Path)
    p.add_argument('--sha256', required=True, help='previously validated image hash')
    p.add_argument('--receipt', required=True, type=Path, help='new private JSON receipt')
    p.add_argument('--write', action='store_true')
    p.add_argument('--diff', action='store_true', help='read and skip matching chunks on retry')
    a = p.parse_args()
    if not re.fullmatch('[0-9a-f]{64}', a.sha256):
        p.error('expected a lowercase SHA-256')
    if a.receipt.exists():
        p.error('receipt already exists; use a new receipt for each attempt')
    size = a.image.stat().st_size
    if size < 4 * MIB or size % MIB:
        p.error('raw image size must be a positive whole number of MiB')
    with a.image.open('rb') as f:
        f.seek(1024)
        if f.read(4) != b'HX\x00\x05':
            p.error('expected a raw HFSX version 5 volume')
    print('Checking complete source image SHA-256...', flush=True)
    with a.image.open('rb') as f:
        if hashlib.file_digest(f, 'sha256').hexdigest() != a.sha256:
            p.error('image checksum differs from the validated image')

    devices = [line.split() for line in run(['adb', 'devices']).splitlines()[1:] if line.strip()]
    if len(devices) != 1 or devices[0][1] != 'recovery':
        p.error('expected exactly one device in recovery')
    adb = ['adb', '-s', devices[0][0]]

    def shell(cmd, timeout=180):
        return run([*adb, 'shell', cmd], timeout)

    def unmounted():
        # Resolve mount aliases too, rather than relying on a /data name.
        mounts = shell('cat /proc/mounts')
        for line in mounts.splitlines():
            source, target = line.split()[:2]
            if target == '/data' or (source.startswith('/dev/block/') and
                                    shell('readlink -f ' + source) == DEV):
                raise RuntimeError('USERDATA is mounted; unmount it before writing')

    if shell('getprop ro.product.device') != 'dreamlte' or not shell('getprop ro.twrp.version'):
        p.error('requires dreamlte running TWRP')
    if shell('readlink -f ' + BY_NAME + 'USERDATA') != DEV:
        p.error('S8 USERDATA alias does not resolve to sda24')
    capacity = int(shell('blockdev --getsize64 ' + DEV))
    if capacity != 58556678144 or size > capacity:
        p.error('unexpected S8 capacity or image does not fit')
    unmounted()

    def protected():
        # Hash all named partitions except USERDATA and TWRP's mounted CACHE.
        return shell('for part in ' + BY_NAME + '*; do '
                     'case "${part##*/}" in USERDATA|CACHE) continue;; esac; '
                     'sha256sum "$part" || exit 1; done', 300)

    def gpt():
        sectors = int(shell('cat /sys/class/block/sda/size'))
        return [digest(shell(f'dd if=/dev/block/sda bs=512 skip={offset} count={count} '
                             '2>/dev/null | sha256sum'))
                for offset, count in ((0, 34), (sectors - 33, 33))]

    before, gpt_before = protected(), gpt()
    receipt = dict(image_sha256=a.sha256, image_bytes=size, partition=DEV,
                   partition_bytes=capacity, protected_before=before,
                   gpt_before=gpt_before, verified_bytes=0, complete=False)

    def save():
        a.receipt.write_text(json.dumps(receipt, indent=2) + '\n')

    save()
    print(f'Preflight PASS: dreamlte TWRP, unmounted {DEV}, {size} bytes fit {capacity}', flush=True)
    if not a.write:
        print('Preflight only. Add --write to replace USERDATA.', flush=True)
        return

    started = time.monotonic()
    source_hash = hashlib.sha256()
    try:
        with tempfile.TemporaryDirectory(prefix='dreamlte-root-') as tmp, a.image.open('rb') as source:
            local = Path(tmp) / 'chunk.gz'
            for offset in range(0, size, CHUNK):
                data = source.read(min(CHUNK, size - offset))
                if len(data) != min(CHUNK, size - offset):
                    raise RuntimeError('Source image truncated during write')
                source_hash.update(data)
                want = hashlib.sha256(data).hexdigest()
                seek, count = offset // MIB, len(data) // MIB

                def readback():
                    return digest(shell(f'dd if={DEV} bs={MIB} skip={seek} count={count} '
                                        '2>/dev/null | sha256sum'))

                unmounted()
                same = a.diff and readback() == want
                if not same:
                    if not any(data):
                        shell(f'dd if=/dev/zero of={DEV} bs={MIB} seek={seek} '
                              f'count={count} conv=fsync')
                    else:
                        with gzip.open(local, 'wb', compresslevel=1) as output:
                            output.write(data)
                        run([*adb, 'push', str(local), '/tmp/dreamlte-root-chunk.gz'])
                        # Decompress to RAM first: a failed decompressor cannot
                        # be hidden by dd's pipeline exit status.
                        shell('gzip -dc /tmp/dreamlte-root-chunk.gz > /tmp/dreamlte-root-chunk.raw')
                        if int(shell('wc -c < /tmp/dreamlte-root-chunk.raw')) != len(data):
                            raise RuntimeError('Short decompressed chunk')
                        if digest(shell('sha256sum /tmp/dreamlte-root-chunk.raw')) != want:
                            raise RuntimeError('Uploaded chunk checksum mismatch')
                        shell(f'dd if=/tmp/dreamlte-root-chunk.raw of={DEV} bs={MIB} '
                              f'seek={seek} count={count} conv=fsync')
                    if readback() != want:
                        raise RuntimeError(f'USERDATA readback mismatch at byte {offset}')
                receipt['verified_bytes'] = offset + len(data)
                save()
                rate = receipt['verified_bytes'] / MIB / max(time.monotonic() - started, 1)
                print(f"Verified {receipt['verified_bytes'] // MIB}/{size // MIB} MiB "
                      f'({rate:.1f} MiB/s)' + (' already matched' if same else ''), flush=True)
        if source_hash.hexdigest() != a.sha256:
            raise RuntimeError('Source image changed during write')
        shell('sync')
        print('Checking full on-device image SHA-256...', flush=True)
        actual = digest(shell(f'dd if={DEV} bs={MIB} count={size // MIB} '
                              '2>/dev/null | sha256sum', 1200))
        receipt['device_sha256'] = actual
        if actual != a.sha256:
            raise RuntimeError('Full on-device image checksum mismatch')
        receipt['complete'] = True
    finally:
        receipt['protected_after'] = protected()
        receipt['gpt_after'] = gpt()
        receipt['protected_unchanged'] = receipt['protected_after'] == before
        receipt['gpt_unchanged'] = receipt['gpt_after'] == gpt_before
        save()
    if not receipt['protected_unchanged'] or not receipt['gpt_unchanged']:
        raise RuntimeError('Protected partition or GPT hash changed')
    shell('rm -f /tmp/dreamlte-root-chunk.gz /tmp/dreamlte-root-chunk.raw')
    print('PASS: full USERDATA image verified; protected partitions and GPT unchanged.', flush=True)


if __name__ == '__main__':
    main()
