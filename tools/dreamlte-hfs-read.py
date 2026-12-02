#!/usr/bin/env python3
"""Read the S8 HFSX USERDATA through existing TWRP; never writes the phone.

Usage: dreamlte-hfs-read.py ls|stat PATH
       dreamlte-hfs-read.py get PATH PRIVATE_OUTPUT

Uses the donor's HFS catalog parser with the verified S8 device path.
Downloaded Apple files must stay outside git.
"""
import importlib.util
from pathlib import Path
import subprocess
import sys


def main():
    if len(sys.argv) not in (3, 4) or sys.argv[1] not in ('ls', 'stat', 'get'):
        raise SystemExit(__doc__)
    if (sys.argv[1] == 'get') != (len(sys.argv) == 4):
        raise SystemExit(__doc__)
    if sys.argv[1] == 'get' and Path(sys.argv[3]).exists():
        raise SystemExit('Output already exists; refusing to overwrite')
    spec = importlib.util.spec_from_file_location('hfs_reader',
                       Path(__file__).with_name('herolte-hfs-read.py'))
    reader = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(reader)
    adb = [reader.ADB] + (['-s', reader.SERIAL] if reader.SERIAL else [])

    def shell(cmd):
        return subprocess.check_output([*adb, 'shell', cmd], text=True).strip()

    if shell('getprop ro.product.device') != 'dreamlte' or not shell('getprop ro.twrp.version'):
        raise SystemExit('Requires the S8 in existing TWRP recovery')
    reader.DEV = '/dev/block/sda24'
    if shell('readlink -f /dev/block/platform/11120000.ufs/by-name/USERDATA') != reader.DEV:
        raise SystemExit('Unexpected S8 USERDATA alias')
    if int(shell('blockdev --getsize64 ' + reader.DEV)) != 58556678144:
        raise SystemExit('Unexpected S8 USERDATA capacity')
    reader.main()


if __name__ == '__main__':
    main()
