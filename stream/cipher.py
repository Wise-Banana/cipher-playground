import primitives.xor

TAPS = {
    8:  (7, 5),
    16: (15, 14),
    32: (31, 21),
}

def generate_keystream(key: bytes, length: int, register_size: int = 8) -> bytes:
    if register_size not in TAPS:
        raise ValueError(f"Unsupported register size: {register_size}. Choose 8, 16, or 32.")
    num_bytes = register_size // 8
    if len(key) < num_bytes:
        raise ValueError(f"{register_size}-bit LFSR needs at least {num_bytes} key bytes.")
    state = key[0]

    # Seed state from the first num_bytes of the key
    state = 0
    for i in range(num_bytes):
        state = (state << 8) | key[i]

    tap_a, tap_b = TAPS[register_size]
    keystream = bytearray()

    while (len(keystream) < length):
        outputByte = 0

        for _ in range(8):
            outputBit = state & 1
            outputByte = (outputByte << 1) | outputBit

            newBit = ((state >> tap_a) & 1) ^ ((state >> tap_b) & 1)
            state = (state >> 1) | (newBit << (register_size - 1))

        keystream.append(outputByte)
    return bytes(keystream)

def encrypt(plaintext: bytes, key: bytes, register_size: int = 8) -> bytes:
    keystream = generate_keystream(key, len(plaintext), register_size)
    return primitives.xor.xor_bytes(plaintext, keystream)

def decrypt(ciphertext: bytes, key: bytes, register_size: int = 8) -> bytes:
    return encrypt(ciphertext, key, register_size)


if __name__ == "__main__":
    key_8  = b"\xAB"
    key_16 = b"\xAB\xCD"
    key_32 = b"\xAB\xCD\xEF\x01"
    msg    = b"Hello, stream cipher!"

    for size, key in [(8, key_8), (16, key_16), (32, key_32)]:
        enc = encrypt(msg, key, size)
        dec = decrypt(enc, key, size)
        print(f"[{size}-bit]")
        print(f"  Original: {msg}")
        print(f"  Encrypted: {enc.hex()}")
        print(f"  Decrypted: {dec}")
        print(f"  Match: {msg == dec}\n")

