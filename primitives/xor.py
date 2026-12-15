# XOR utilities.
# XOR is the workhorse of symmetric encryption — combining key material with plaintext.
# Implement: xor_bytes(a: bytes, b: bytes) -> bytes

def xor_bytes(a: bytes, b: bytes) -> bytes:
    """XOR two byte strings of equal length."""
    if len(a) != len(b):
        raise ValueError("Byte strings must be of equal length for XOR operation.")
    
    result = bytearray()
    for byte_a, byte_b in zip(a, b):
        result.append(byte_a ^ byte_b)

    return bytes(result)
