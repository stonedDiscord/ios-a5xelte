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

if __name__ == '__main__': unittest.main()
