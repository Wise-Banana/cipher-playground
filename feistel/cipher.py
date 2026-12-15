import primitives.xor
import primitives.sbox
import secrets
import random

_rng = random.Random(42)
SBOX = list(range(256))
_rng.shuffle(SBOX)

def encrypt(plaintext: bytes, key: bytes, rounds: int) -> bytes:
    subkeys    = generate_subkeys(key, rounds)
    block_size = len(subkeys[0]) * 2       # each half = one subkey length
    padded     = pad(plaintext, block_size)
    ciphertext = b""
    for i in range(0, len(padded), block_size):
        ciphertext += encrypt_block(padded[i:i + block_size], subkeys)
    return ciphertext

def encrypt_block(block: bytes, subkeys: list[bytes]) -> bytes:
    left  = block[:len(block) // 2]
    right = block[len(block) // 2:]
    for subkey in subkeys:
        temp = round_function(right, subkey, SBOX)
        left, right = right, primitives.xor.xor_bytes(left, temp)
    return right + left

def decrypt(ciphertext: bytes, key: bytes, rounds: int) -> bytes:
    subkeys    = generate_subkeys(key, rounds)
    block_size = len(subkeys[0]) * 2
    plaintext  = b""
    for i in range(0, len(ciphertext), block_size):
        plaintext += decrypt_block(ciphertext[i:i + block_size], subkeys)
    return unpad(plaintext)

def decrypt_block(block: bytes, subkeys: list[bytes]) -> bytes:
    left  = block[:len(block) // 2]
    right = block[len(block) // 2:]
    for subkey in reversed(subkeys):
        temp = round_function(right, subkey, SBOX)
        left, right = right, primitives.xor.xor_bytes(left, temp)
    return right + left

def pad(data: bytes, block_size: int) -> bytes:
    # PKCS#7: pad with N bytes of value N, where N = bytes needed to reach block boundary.
    # If already aligned, add a full block of padding so unpad is always unambiguous.
    n = block_size - (len(data) % block_size)
    return data + bytes([n] * n)

def unpad(data: bytes) -> bytes:
    if not data:
        raise ValueError("Cannot unpad empty data.")
    n = data[-1]
    if n == 0 or n > len(data):
        raise ValueError("Invalid padding.")
    return data[:-n]

def round_function(half_block: bytes, subkey: bytes, sbox: list[int]) -> bytes:
    xored  = primitives.xor.xor_bytes(half_block, subkey)
    return bytes(primitives.sbox.substitute(b, sbox) for b in xored)

def generate_subkeys(key: bytes, rounds: int) -> list[bytes]:
    keysize = len(key) // rounds
    if keysize == 0:
        raise ValueError(f"Key too short: need at least {rounds} bytes for {rounds} rounds.")
    return [key[i * keysize:(i + 1) * keysize] for i in range(rounds)]

def generate_key(keylength: int) -> bytes:
    return secrets.token_bytes(keylength)


if __name__ == "__main__":
    key = generate_key(32)

    msg = b"GOOODBYE"
    enc = encrypt(msg, key, 8)
    dec = decrypt(enc, key, 8)
    print(f"Original:  {msg}")
    print(f"Encrypted: {enc.hex()}")
    print(f"Decrypted: {dec}")
    print(f"Match: {msg == dec}")

    msg2 = b"This message is longer than one block and has odd length!"
    enc2 = encrypt(msg2, key, 8)
    dec2 = decrypt(enc2, key, 8)
    print(f"Original:  {msg2}")
    print(f"Encrypted: {enc2.hex()}")
    print(f"Decrypted: {dec2}")
    print(f"Match: {msg2 == dec2}")
