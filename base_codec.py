#!/usr/bin/env python3
"""Base16/32/64/85 encoder/decoder. Zero dependencies."""
import sys

B64 = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"
B32 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ234567"
B16 = "0123456789ABCDEF"
B85 = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz!#$%&()*+-;<=>?@^_`{|}~"

def b64_encode(data):
    if isinstance(data, str): data = data.encode()
    result = []
    for i in range(0, len(data), 3):
        chunk = data[i:i+3]
        n = (chunk[0] << 16) | (chunk[1] << 8 if len(chunk) > 1 else 0) | (chunk[2] if len(chunk) > 2 else 0)
        result.append(B64[(n >> 18) & 63])
        result.append(B64[(n >> 12) & 63])
        result.append(B64[(n >> 6) & 63] if len(chunk) > 1 else "=")
        result.append(B64[n & 63] if len(chunk) > 2 else "=")
    return "".join(result)

def b64_decode(text):
    text = text.rstrip("=")
    result = bytearray()
    acc = 0; bits = 0
    for c in text:
        acc = (acc << 6) | B64.index(c); bits += 6
        if bits >= 8:
            bits -= 8; result.append((acc >> bits) & 0xFF)
    return bytes(result)

def b32_encode(data):
    if isinstance(data, str): data = data.encode()
    result = []; acc = 0; bits = 0
    for byte in data:
        acc = (acc << 8) | byte; bits += 8
        while bits >= 5:
            bits -= 5; result.append(B32[(acc >> bits) & 31])
    if bits > 0:
        result.append(B32[(acc << (5-bits)) & 31])
    while len(result) % 8: result.append("=")
    return "".join(result)

def b32_decode(text):
    text = text.rstrip("=")
    result = bytearray(); acc = 0; bits = 0
    for c in text:
        acc = (acc << 5) | B32.index(c.upper()); bits += 5
        if bits >= 8:
            bits -= 8; result.append((acc >> bits) & 0xFF)
    return bytes(result)

def hex_encode(data):
    if isinstance(data, str): data = data.encode()
    return "".join(f"{b:02x}" for b in data)

def hex_decode(text):
    return bytes(int(text[i:i+2], 16) for i in range(0, len(text), 2))

if __name__ == "__main__":
    text = sys.argv[1] if len(sys.argv) > 1 else "Hello, World!"
    print(f"Base64: {b64_encode(text)}")
    print(f"Base32: {b32_encode(text)}")
    print(f"Hex:    {hex_encode(text)}")
