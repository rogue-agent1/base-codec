from base_codec import b64_encode, b64_decode, b32_encode, b32_decode, hex_encode, hex_decode
assert b64_encode("Hello") == "SGVsbG8="
assert b64_decode("SGVsbG8=") == b"Hello"
assert b64_encode("") == ""
b32 = b32_encode("test")
assert b32_decode(b32) == b"test"
assert hex_encode("AB") == "4142"
assert hex_decode("4142") == b"AB"
print("Base codec tests passed")