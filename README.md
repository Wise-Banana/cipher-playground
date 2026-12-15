# Cipher Playground

An educational exploration of symmetric encryption — built from scratch to understand *why* modern ciphers are designed the way they are.

## What this is

This repo implements cryptographic primitives from first principles: Feistel networks, stream ciphers, and the building blocks underneath them. Every implementation is tested against known vectors and documented so the design decisions are legible.

**This is a learning artifact.** None of these implementations should be used to encrypt real data. For that, use `libsodium` or the `cryptography` library.

## Threat model (what this teaches, not what it protects)

- Demonstrates: confusion, diffusion, key scheduling, substitution-permutation networks
- Does not demonstrate: constant-time guarantees, side-channel resistance, production key management

## Structure

```
/feistel/       - Feistel network implementation and tests
/stream/        - Stream cipher experiments
/primitives/    - Shared building blocks (S-boxes, permutations, XOR utilities)
/tests/         - NIST test vectors and known-answer tests
/docs/          - Design notes and references
```

## Running tests

```bash
/feistel/       "python -m feistel.cipher"
/stream/        ""
```

## References

- Applied Cryptography — Bruce Schneier
- The Design of Rijndael — Joan Daemen & Vincent Rijmen
- NIST FIPS 197 (AES specification)
