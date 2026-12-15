# Cipher Playground

An educational exploration of symmetric encryption — built from scratch to understand *why* modern ciphers are designed the way they are.

## What this is

This repo implements cryptographic primitives from first principles: a Feistel block cipher, an LFSR-based stream cipher, and the shared building blocks underneath them. Every implementation is documented so the design decisions are legible.

**This is for practice.** None of these should be used to encrypt real data.

## Threat model (what this teaches, not what it protects)

- Demonstrates: confusion, diffusion, key scheduling, substitution-permutation networks, keystream generation

## Structure

```
cipher-playground/
├── primitives/
│   ├── xor.py              XOR two byte arrays — foundation of all symmetric encryption
│   ├── sbox.py             Substitution box — provides non-linearity (confusion)
│   └── permutations.py     Bit permutations — provides diffusion
├── feistel/
│   └── cipher.py           Feistel block cipher with PKCS#7 padding and chunking
├── stream/
│   └── cipher.py           LFSR-based stream cipher (8, 16, and 32-bit register sizes)
├── tests/
   ├── test_feistel.py     Roundtrip, padding, and property tests for the Feistel cipher
   ├── test_stream.py      Roundtrip, keystream, and property tests for the stream cipher
```

## Implementations

### Feistel Block Cipher (`feistel/cipher.py`)

A Feistel network with a configurable number of rounds. Splits each block into two halves and applies a round function (XOR + S-box substitution) across N rounds. Decryption runs the same loop with subkeys reversed — no separate inverse needed.

- Key derivation: rotating key slices as subkeys
- Padding: PKCS#7 — handles messages of any length
- Block size: derived from key length and round count (`(len(key) // rounds) * 2` bytes)

### Stream Cipher (`stream/cipher.py`)

An LFSR (Linear Feedback Shift Register) based stream cipher. Stretches a short key into a pseudorandom keystream, then XORs it with the message. Encrypt and decrypt are the same operation.

- Register sizes: 8-bit, 16-bit, 32-bit
- Tap positions are maximal-length for each register size (full cycle before repeating)

### Primitives (`primitives/`)

| File | Purpose |
|---|---|
| `xor.py` | XOR two equal-length byte arrays |
| `sbox.py` | Byte substitution via lookup table; builds inverse S-box |
| `permutations.py` | Bit-level permutation by index table |

## Running

**Manual — Feistel cipher:**
```bash
python -m feistel.cipher
```

**Manual — Stream cipher (tests all three register sizes):**
```bash
python -m stream.cipher
```

**Test suite:**
```bash
pytest tests/ -v
```
