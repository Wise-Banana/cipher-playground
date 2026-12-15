# Bit and byte permutations.
# Provides diffusion — spreading one input bit's influence across the output.
# Implement: permute_bits(block: int, table: list[int], block_size: int) -> int
def permute_bits(block: int, table: list[int], block_size: int) -> int:
    if block_size <= 0:
        raise ValueError("Block size must be positive.")
    result = 0
    for i in table:
        shift = block_size - 1 - i
        bit = (block >> shift) & 1
        result = (result << 1) | bit
    
    return result
