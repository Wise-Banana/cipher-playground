# Substitution box (S-box).
# Provides non-linearity — without it a cipher is just linear algebra and breaks trivially.
# Implement: substitute(byte: int, sbox: list[int]) -> int
#            build_inverse_sbox(sbox: list[int]) -> list[int]

def substitute(byte: int, sbox: list[int]) -> int:
    if not 0 <= byte <= 255:
        raise ValueError("Input must be a valid byte.")
    if byte >= len(sbox):
        raise ValueError("S-box does not contain this input.")

    return sbox[byte];

def build_inverse_sbox(sbox: list[int]) -> list[int]:
    inverse = [0] * len(sbox)
    for i in range(len(sbox)):
        sVal = sbox[i]
        inverse[sVal] = i
    return inverse;
