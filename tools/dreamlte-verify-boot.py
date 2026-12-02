#!/usr/bin/env python3
"""Verify a packaged S8 USB trial, including its embedded USB opt-in."""
import argparse
import hashlib
import importlib.util
from pathlib import Path
import struct

p = argparse.ArgumentParser(description=__doc__)
p.add_argument('stock', type=Path)
p.add_argument('loader', type=Path)
p.add_argument('payload', type=Path)
p.add_argument('image', type=Path)
a = p.parse_args()
spec = importlib.util.spec_from_file_location(
    'boot_packer', Path(__file__).with_name('herolte-pack-boot.py'))
packer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(packer)
stock_bytes = a.stock.read_bytes()
image_bytes = a.image.read_bytes()
stock = packer.parse(stock_bytes)
image = packer.parse(image_bytes)
assert len(image_bytes) <= 41943040, 'image exceeds S8 BOOT size'
for key in ('ramdisk', 'second', 'dt', 'kernel_addr', 'ramdisk_addr',
            'second_addr', 'tags_addr', 'page', 'unused', 'name', 'cmdline'):
    assert image[key] == stock[key], f'stock field changed: {key}'
_, entries = packer.dtbh_entries(image['dt'])
assert any(entry[0] == 8895 for entry in entries), 'not an S8 DTBH'
payload = a.payload.read_bytes()
loader = a.loader.read_bytes()
assert payload[:8] == b'SWEETXNU', 'invalid payload magic'
assert struct.unpack_from('<I', payload, 8)[0] == 1, 'unknown payload version'
offset = (len(loader) + 4095) & ~4095
assert image['kernel'][offset:] == payload, 'embedded payload differs'
expected_loader = bytearray(loader)
stock_header = packer.image_header(stock['kernel'])
assert stock_header is not None, 'stock ARM64 header missing'
struct.pack_into('<3Q', expected_loader, 8, stock_header[0],
                 (len(image['kernel']) + 0x10000 + 0xfff) & ~0xfff,
                 stock_header[2])
assert image['kernel'][:len(loader)] == expected_loader, 'loader differs'
assert image['kernel'][len(loader):offset] == bytes(offset - len(loader))
command = payload[0x48:0x48 + 608].split(b'\0')[0].decode()
options = command.split()
usb_options = [option for option in options if option.startswith('dreamlteusb=')]
assert usb_options == ['dreamlteusb=2'], 'USB trial needs exactly dreamlteusb=2'
assert '-enable_kprintf_spam' in options, 'kernel console output disabled'
assert 'startup_debug=1' in options, 'startup diagnostics missing'
assert image['tail'] == b'SEANDROIDENFORCE', 'unexpected image tail'
print('PASS: S8 stock metadata/ramdisk/DTBH, loader, embedded payload, USB opt-in and size')
print('command:', command)
print('image_sha256:', hashlib.sha256(image_bytes).hexdigest())
