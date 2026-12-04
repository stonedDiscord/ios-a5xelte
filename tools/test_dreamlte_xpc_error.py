"""Synthetic format fixtures; these are not captured device replies."""
import importlib.util
from pathlib import Path
import struct
import unittest

spec = importlib.util.spec_from_file_location('decoder', Path(__file__).with_name('dreamlte-xpc-error.py'))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
w = lambda n: struct.pack('<I', n)
def padded(b):
    return b + b'\0' * (-len(b) % 4)
def string(s):
    b = s.encode() + b'\0'
    return w(0x9000) + w(len(b)) + padded(b)
def dictionary(entries):
    body = w(len(entries)) + b''.join(padded(k.encode() + b'\0') + v for k, v in entries)
    return w(0xf000) + w(len(body)) + body
header = w(0x42133742) + w(5)

class DecoderTests(unittest.TestCase):
    def fixture(self):
        return header + dictionary([('ReplyErrorExtended', dictionary([
            ('ErrorPath', string('/private/var/example')),
            ('ErrorPOSIXErrno', w(0x3000) + struct.pack('<q', 2)),
        ]))])
    def test_nested_error(self):
        self.assertEqual(m.decode(self.fixture())['ReplyErrorExtended']['ErrorPOSIXErrno'], 2)
    def test_every_truncation(self):
        b = self.fixture()
        for n in range(len(b)):
            with self.subTest(n=n), self.assertRaises(m.DecodeError):
                m.decode(b[:n])
    def test_bad_extent(self):
        b = bytearray(self.fixture()); b[12:16] = w(0xffffffff)
        with self.assertRaises(m.DecodeError): m.decode(b)
    def test_duplicate_key(self):
        with self.assertRaises(m.DecodeError):
            m.decode(header + dictionary([('a', string('x')), ('a', string('y'))]))
    def test_unsupported_type(self):
        with self.assertRaises(m.DecodeError): m.decode(header + w(0x8000))
    def test_unterminated_string(self):
        with self.assertRaises(m.DecodeError): m.decode(header + w(0x9000) + w(4) + b'abcd')
    def test_trailing_bytes(self):
        with self.assertRaises(m.DecodeError): m.decode(self.fixture() + w(0))

class MachFramingTests(unittest.TestCase):
    def message(self, body, complex=False):
        return struct.pack('<6I', 0x80000000 if complex else 0,
                           24 + len(body), 0, 0, 0, 42) + body
    def test_scalar_excludes_trailer(self):
        self.assertEqual(m.split_mach64(self.message(b'abcd') + b'trailer'), (b'abcd', []))
    def test_mixed_port_and_ool(self):
        port = struct.pack('<III', 123, 0, 0)
        ool = struct.pack('<QII', 0x12340000, 1 << 24, 4096)
        inline, descriptors = m.split_mach64(self.message(w(2) + port + ool + b'body', True))
        self.assertEqual(inline, b'body')
        self.assertEqual(descriptors[1]['address'], 0x12340000)
        self.assertEqual(descriptors[1]['size'], 4096)
    def test_truncated_ool(self):
        ool = struct.pack('<QII', 0x12340000, 1 << 24, 4096)
        for n in range(16):
            with self.subTest(n=n), self.assertRaises(m.DecodeError):
                m.split_mach64(self.message(w(1) + ool[:n], True))
    def test_unknown_descriptor(self):
        with self.assertRaises(m.DecodeError):
            m.split_mach64(self.message(w(1) + bytes(11) + bytes([255]), True))

if __name__ == '__main__': unittest.main()
