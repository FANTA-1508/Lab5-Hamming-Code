def encode(string):

    encoded_bits = ""
    for char in string:

        binary_char = f"{ord(char):08b}"

        for bit in binary_char:
            encoded_bits += bit * 3
            
    return encoded_bits

def decode(bits):

    corrected_bits = ""

    for i in range(0, len(bits), 3):
        triplet = bits[i : i+3]
        if triplet.count('1') > 1:
            corrected_bits += '1'
        else:
            corrected_bits += '0'

    text = ""

    for i in range(0, len(corrected_bits), 8):
        byte = corrected_bits[i : i+8]

        if len(byte) == 8:

            text += chr(int(byte, 2))
            
    return text
