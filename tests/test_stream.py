import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import pytest
from stream.cipher import encrypt, decrypt, generate_keystream


# --- Roundtrip tests ---

def test_roundtrip_8bit():
    key = b"\xAB"
    msg = b"Hello, World!"
    assert decrypt(encrypt(msg, key, 8), key, 8) == msg

def test_roundtrip_16bit():
    key = b"\xAB\xCD"
    msg = b"Hello, World!"
    assert decrypt(encrypt(msg, key, 16), key, 16) == msg

def test_roundtrip_32bit():
    key = b"\xAB\xCD\xEF\x01"
    msg = b"Hello, World!"
    assert decrypt(encrypt(msg, key, 32), key, 32) == msg


# --- Keystream tests ---

def test_same_key_same_keystream():
    key = b"\x42"
    assert generate_keystream(key, 16) == generate_keystream(key, 16)

def test_different_keys_different_keystream():
    assert generate_keystream(b"\x01", 16) != generate_keystream(b"\x02", 16)

def test_keystream_length():
    key = b"\xAB"
    assert len(generate_keystream(key, 50)) == 50


# --- Cipher properties ---

def test_encrypted_differs_from_plaintext():
    key = b"\xAB"
    msg = b"Hello!"
    assert encrypt(msg, key) != msg

def test_different_keys_different_ciphertext():
    msg = b"Hello!"
    assert encrypt(msg, b"\x01") != encrypt(msg, b"\x02")

def test_decrypt_is_encrypt():
    key = b"\xAB"
    msg = b"Hello!"
    ciphertext = encrypt(msg, key)
    assert encrypt(ciphertext, key) == msg


# --- Error handling ---

def test_invalid_register_size():
    with pytest.raises(ValueError):
        generate_keystream(b"\xAB", 10, register_size=12)

def test_key_too_short_for_register_size():
    with pytest.raises(ValueError):
        generate_keystream(b"\xAB", 10, register_size=16)
