from huffman_base import get_hex, get_bin
from huffman_tree import build_huffman_tree, build_codes
import os
import pickle

def encode_file(file_path):
    with open(file_path, 'rb') as f:
        data = f.read()

    freq = {}
    for byte in data:
        freq[byte] = freq.get(byte, 0) + 1

    root = build_huffman_tree(freq)
    codes = build_codes(root)

    bit_string = ''
    for byte in data:
        bit_string += codes[byte]

    # Calculate padding
    padding = 8 - (len(bit_string) % 8)
    if padding != 8:
        bit_string += '0' * padding

    output_path = file_path + '.huff'
    with open(output_path, 'wb') as f:
        # Save frequency table and padding info first
        freq_data = pickle.dumps((freq, padding))
        freq_len = len(freq_data)
        f.write(freq_len.to_bytes(4, 'big'))
        f.write(freq_data)
        
        # Save bit_string in chunks of 8 bits
        for i in range(0, len(bit_string), 8):
            bits = bit_string[i:i+8]
            f.write(bytes([int(bits, 2)]))

    return output_path

def decode_file(file_path):
    with open(file_path, 'rb') as f:
        # Read frequency table and padding
        freq_len = int.from_bytes(f.read(4), 'big')
        freq_data = f.read(freq_len)
        freq, padding = pickle.loads(freq_data)
        
        # Read encoded data
        byte_data = f.read()

    bit_string = ''.join(get_bin(byte) for byte in byte_data)
    
    # Remove padding
    if padding != 8:
        bit_string = bit_string[:-padding]

    root = build_huffman_tree(freq)
    decoded_bytes = bytearray()

    node = root
    for bit in bit_string:
        node = node.right if bit == '1' else node.left
        if node.left is None and node.right is None:
            decoded_bytes.append(node.content)
            node = root

    output_path = file_path + '.dehuff'
    with open(output_path, 'wb') as f:
        f.write(decoded_bytes)

    return output_path