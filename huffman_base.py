def get_hex(bits: str) -> int:
    """8 bit ('01101010') -> 1 byte (106)"""
    return int(bits, 2)

def get_bin(byte_val: int) -> str:
    """1 byte (106) -> 8 bit string ('01101010')"""
    return format(byte_val, '08b')
