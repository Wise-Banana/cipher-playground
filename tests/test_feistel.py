import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import pytest
from feistel.cipher import encrypt, decrypt, generate_key


# --- Roundtrip tests ---

def test_roundtrip_short_message():
    key = generate_key(32)
    msg = b"HELLOWOR"
    assert decrypt(encrypt(msg, key, 8), key, 8) == msg

def test_roundtrip_long_message():
    key = generate_key(32)
    msg = b"This message is longer than one block and needs chunking!"
    assert decrypt(encrypt(msg, key, 8), key, 8) == msg

def test_roundtrip_odd_length_message():
    key = generate_key(32)
    msg = b"OddLength!"   # not a multiple of block size — tests padding
    assert decrypt(encrypt(msg, key, 8), key, 8) == msg

def test_roundtrip_single_byte():
    key = generate_key(32)
    msg = b"X"
    assert decrypt(encrypt(msg, key, 8), key, 8) == msg

def test_roundtrip_empty_message():
    key = generate_key(32)
    msg = b""
    assert decrypt(encrypt(msg, key, 8), key, 8) == msg


# --- Cipher properties ---

def test_encrypted_differs_from_plaintext():
    key = generate_key(32)
    msg = b"HELLOWOR"
    assert encrypt(msg, key, 8) != msg

def test_different_keys_different_ciphertext():
    msg = b"HELLOWOR"
    key1 = generate_key(32)
    key2 = generate_key(32)
    assert encrypt(msg, key1, 8) != encrypt(msg, key2, 8)

def test_different_messages_different_ciphertext():
    key = generate_key(32)
    assert encrypt(b"HELLOWOR", key, 8) != encrypt(b"BYEBYEBY", key, 8)

def test_ciphertext_length_is_multiple_of_block_size():
    key = generate_key(32)
    block_size = (len(key) // 8) * 2
    for msg in [b"Hi", b"HELLOWOR", b"A longer message here!"]:
        ct = encrypt(msg, key, 8)
        assert len(ct) % block_size == 0


# --- Error handling ---

def test_key_too_short_raises():
    with pytest.raises(ValueError):
        encrypt(b"HELLOWOR", b"\x01", 8)   # 1 byte key, 8 rounds → keysize=0
