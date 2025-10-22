"""
Super Encryption Cipher (Extended Vigenere + Columnar Transposition)
Versi Aman (Base64 Encoded)
Aman digunakan untuk web & teks biasa.
"""

import base64

# ===== Extended Vigenere Cipher =====
def extended_vigenere_encrypt(text, key):
    key_bytes = key.encode('utf-8')
    text_bytes = text.encode('utf-8')
    result = bytearray()
    for i in range(len(text_bytes)):
        result.append((text_bytes[i] + key_bytes[i % len(key_bytes)]) % 256)
    return bytes(result)

def extended_vigenere_decrypt(data_bytes, key):
    key_bytes = key.encode('utf-8')
    result = bytearray()
    for i in range(len(data_bytes)):
        result.append((data_bytes[i] - key_bytes[i % len(key_bytes)]) % 256)
    return bytes(result).decode('utf-8', errors='ignore')


# ===== Columnar Transposition =====
def columnar_transposition_encrypt(text, key):
    n = len(key)
    order = sorted(range(n), key=lambda i: key[i])
    rows = (len(text) + n - 1) // n
    padded = text.ljust(rows * n, 'X')
    table = [padded[i:i + n] for i in range(0, len(padded), n)]
    return ''.join(''.join(row[i] for row in table) for i in order)

def columnar_transposition_decrypt(text, key):
    n = len(key)
    order = sorted(range(n), key=lambda i: key[i])
    rows = (len(text) + n - 1) // n
    col_len = len(text) // n
    extra = len(text) % n
    col_lengths = [col_len + (1 if i < extra else 0) for i in range(n)]

    cols_data = []
    idx = 0
    for i in range(n):
        l = col_lengths[order.index(i)]
        cols_data.append(text[idx:idx + l])
        idx += l

    plain = ""
    for r in range(rows):
        for c in range(n):
            if r < len(cols_data[c]):
                plain += cols_data[c][r]
    return plain.rstrip('X')


# ===== Super Encryption =====
def encrypt(plaintext: str, key: str) -> str:
    """
    key = "keyVigenere,keyTransposisi"
    """
    try:
        key_vig, key_col = key.split(',', 1)
    except ValueError:
        raise ValueError("Format kunci harus 'keyVigenere,keyTransposisi'")

    # Step 1: Extended Vigenere (hasil bytes)
    step1_bytes = extended_vigenere_encrypt(plaintext, key_vig)

    # Step 2: Columnar Transposition (pakai string Latin-1)
    step1_text = step1_bytes.decode('latin-1', errors='ignore')
    step2_text = columnar_transposition_encrypt(step1_text, key_col)

    # Step 3: Encode ke Base64 agar hasil bisa ditampilkan aman
    encoded = base64.b64encode(step2_text.encode('latin-1')).decode('utf-8')
    return encoded


def decrypt(ciphertext: str, key: str) -> str:
    """
    key = "keyVigenere,keyTransposisi"
    """
    try:
        key_vig, key_col = key.split(',', 1)
    except ValueError:
        raise ValueError("Format kunci harus 'keyVigenere,keyTransposisi'")

    # Step 1: Decode Base64
    decoded_bytes = base64.b64decode(ciphertext.encode('utf-8'))
    step1_text = decoded_bytes.decode('latin-1')

    # Step 2: Transposisi Kolom Balik
    step2_text = columnar_transposition_decrypt(step1_text, key_col)

    # Step 3: Extended Vigenere Balik (hasil asli)
    step2_bytes = step2_text.encode('latin-1', errors='ignore')
    plaintext = extended_vigenere_decrypt(step2_bytes, key_vig)
    return plaintext
