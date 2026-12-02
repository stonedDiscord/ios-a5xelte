#!/usr/bin/env python3
"""Retrieve the retained DREAMLTE startup console over read-only USB EP0."""
import argparse
from pathlib import Path
import struct
import sys
import time

import usb.core


def read_console(dev):
    header = bytes(dev.ctrl_transfer(0xc0, 0x52, 0, 0x8895, 8, timeout=2000))
    if len(header) != 8 or header[:4] != b'DLOG':
        raise RuntimeError(f'unsupported console response: {header!r}')
    size, = struct.unpack('<I', header[4:])
    if size > 0x200000:
        raise RuntimeError(f'invalid console size: {size}')
    result = bytearray()
    while len(result) < size:
        offset = len(result)
        length = min(512, size - offset)
        chunk = bytes(dev.ctrl_transfer(0xc0, 0x53, offset & 0xffff,
                                       offset >> 16, length, timeout=2000))
        if len(chunk) != length:
            raise RuntimeError(f'short console read at {offset}: {len(chunk)}/{length}')
        result.extend(chunk)
    return bytes(result)


def follow_console(dev, output, seconds):
    """Append new bytes as they arrive, preserving evidence on a later stall."""
    end_time = time.monotonic() + seconds
    offset = 0
    failures = 0
    with output.open('xb') as stream:
        while time.monotonic() < end_time:
            try:
                header = bytes(dev.ctrl_transfer(0xc0, 0x52, 0, 0x8895, 8, timeout=2000))
                if len(header) != 8 or header[:4] != b'DLOG':
                    raise RuntimeError(f'unsupported console response: {header!r}')
                size, = struct.unpack('<I', header[4:])
                if not offset <= size <= 0x200000:
                    raise RuntimeError(f'console cursor changed unexpectedly: {offset}/{size}')
                while offset < size:
                    length = min(512, size - offset)
                    chunk = bytes(dev.ctrl_transfer(0xc0, 0x53, offset & 0xffff,
                                                   offset >> 16, length, timeout=2000))
                    if len(chunk) != length:
                        raise RuntimeError(f'short console read at {offset}: {len(chunk)}/{length}')
                    stream.write(chunk)
                    stream.flush()
                    offset += length
                failures = 0
            except usb.core.USBError as error:
                failures += 1
                print(f'Console USB read failed ({failures}/3); {offset} bytes retained: {error}',
                      file=sys.stderr, flush=True)
                if failures >= 3:
                    raise
            time.sleep(min(0.25, max(0, end_time - time.monotonic())))
    print(f'Saved {offset} followed console bytes to {output}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path, help='private log path (must not exist)')
    parser.add_argument('--follow-seconds', type=float, help='save incremental console bytes for up to 1800 seconds; preserve partial output on USB failure')
    args = parser.parse_args()
    if args.follow_seconds is not None and not 0 < args.follow_seconds <= 1800:
        parser.error('--follow-seconds must be greater than zero and at most 1800')
    if args.output.exists():
        parser.error('output already exists')
    devices = list(usb.core.find(find_all=True, idVendor=0x1209, idProduct=0x0001))
    if len(devices) != 1:
        raise RuntimeError(f'expected exactly one XNU gadget, found {len(devices)}')
    if args.follow_seconds is not None:
        follow_console(devices[0], args.output, args.follow_seconds)
        return
    result = read_console(devices[0])
    with args.output.open('xb') as output:
        output.write(result)
    print(f'Saved {len(result)} retained console bytes to {args.output}')


if __name__ == '__main__':
    try:
        main()
    except (RuntimeError, usb.core.USBError, OSError) as error:
        sys.exit(str(error))
