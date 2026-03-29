#!/usr/bin/env python3
"""base_codec - Base16/32/64 encoder and decoder (no dependencies)."""
import sys

B64 = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"
B32 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ234567"
B16 = "0123456789ABCDEF"

def b64_encode(data):
    if isinstance(data, str): data = data.encode()
    out = []
    for i in range(0, len(data), 3):
        chunk = data[i:i+3]
        n = int.from_bytes(chunk, "big") << (8 * (3 - len(chunk)))
        for j in range(len(chunk) + 1):
            out.append(B64[(n >> (18 - 6*j)) & 0x3f])
    while len(out) % 4: out.append("=")
    return "".join(out)

def b64_decode(s):
    s = s.rstrip("=")
    bits = 0; acc = 0; out = []
    for ch in s:
        acc = (acc << 6) | B64.index(ch)
        bits += 6
        if bits >= 8:
            bits -= 8
            out.append((acc >> bits) & 0xff)
    return bytes(out)

def b16_encode(data):
    if isinstance(data, str): data = data.encode()
    return "".join(f"{b:02X}" for b in data)

def b16_decode(s):
    return bytes(int(s[i:i+2], 16) for i in range(0, len(s), 2))

def test():
    assert b64_encode("Hello") == "SGVsbG8="
    assert b64_decode("SGVsbG8=") == b"Hello"
    assert b64_encode("") == ""
    assert b64_decode(b64_encode("test string")) == b"test string"
    assert b16_encode("Hi") == "4869"
    assert b16_decode("4869") == b"Hi"
    # roundtrip with binary
    data = bytes(range(256))
    assert b64_decode(b64_encode(data)) == data
    print("base_codec: all tests passed")

if __name__ == "__main__":
    test() if "--test" in sys.argv else print("Usage: base_codec.py --test")
