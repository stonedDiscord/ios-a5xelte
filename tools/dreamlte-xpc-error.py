#!/usr/bin/env python3
"""Decode the verified inline subset of iOS 16 XPC serialization.

Input starts at serialization magic, not the Mach header. Descriptor-backed
values and unverified types are deliberately unsupported. No device writes.
"""
import argparse
import json
from pathlib import Path
import struct


class DecodeError(ValueError):
    pass


def decode(data):
    if len(data) > 1024 * 1024:
        raise DecodeError('payload exceeds 1 MiB limit')
    pos = 0

    def take(size, end):
        nonlocal pos
        padded = (size + 3) & ~3
        if padded > end - pos:
            raise DecodeError(f'truncated value at {pos}')
        value = data[pos:pos + size]
        pos += padded
        return value

    def word(end):
        return struct.unpack('<I', take(4, end))[0]

    def value(end, depth):
        nonlocal pos
        if depth > 32:
            raise DecodeError('nesting exceeds 32')
        tag = word(end)
        if tag in (0x3000, 0x4000):
            return struct.unpack('<q' if tag == 0x3000 else '<Q', take(8, end))[0]
        if tag == 0x9000:
            size = word(end)
            if not size:
                raise DecodeError('zero string length')
            raw = take(size, end)
            if raw[-1] != 0:
                raise DecodeError('unterminated string')
            try:
                return raw[:-1].decode('utf-8')
            except UnicodeDecodeError as exc:
                raise DecodeError('invalid UTF-8 string') from exc
        if tag != 0xf000:
            raise DecodeError(f'unsupported tag {tag:#x} at {pos - 4}')
        size = word(end)
        if size < 4 or size & 3 or size > end - pos:
            raise DecodeError('invalid dictionary extent')
        stop = pos + size
        count = word(stop)
        if count > 4096:
            raise DecodeError('dictionary exceeds 4096 entries')
        result = {}
        for _ in range(count):
            nul = data.find(b'\0', pos, stop)
            if nul < 0:
                raise DecodeError('unterminated dictionary key')
            raw = take(nul - pos + 1, stop)
            try:
                key = raw[:-1].decode('utf-8')
            except UnicodeDecodeError as exc:
                raise DecodeError('invalid UTF-8 key') from exc
            if key in result:
                raise DecodeError('duplicate dictionary key')
            result[key] = value(stop, depth + 1)
        if pos != stop:
            raise DecodeError('dictionary length/count mismatch')
        return result

    if word(len(data)) != 0x42133742 or word(len(data)) != 5:
        raise DecodeError('unsupported XPC magic/version')
    result = value(len(data), 0)
    if pos != len(data):
        raise DecodeError('trailing bytes')
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('payload', type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(decode(args.payload.read_bytes()), indent=2))
    except DecodeError as exc:
        parser.exit(1, f'decode failed: {exc}\n')
