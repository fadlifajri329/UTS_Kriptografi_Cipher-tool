"""
Hill Cipher
------------
Format seragam:
    encrypt(plaintext, key)
    decrypt(ciphertext, key)

Catatan:
- Hanya huruf A–Z (case-insensitive)
- Spasi dan karakter non-huruf diabaikan
- Kunci diberikan dalam bentuk string angka, dipisahkan koma, misalnya:
    "17,17,5,21,18,21,2,2,19" (artinya matriks 3x3)
"""

import numpy as np
import re

# ======== Helper Fungsi ========

def text_to_numbers(text):
    return [ord(c) - ord('A') for c in text.upper() if c.isalpha()]

def numbers_to_text(nums):
    return ''.join(chr(n % 26 + ord('A')) for n in nums)

def chunk_list(lst, size):
    return [lst[i:i + size] for i in range(0, len(lst), size)]

def mod_inverse_matrix(matrix, modulus=26):
    """Cari inverse matriks modulo 26"""
    det = int(round(np.linalg.det(matrix))) % modulus
    det_inv = None
    for i in range(modulus):
        if (det * i) % modulus == 1:
            det_inv = i
            break
    if det_inv is None:
        raise ValueError("Determinant tidak memiliki invers modulo 26.")

    matrix_modinv = (
        det_inv * np.round(det * np.linalg.inv(matrix)).astype(int) % modulus
    ) % modulus
    return matrix_modinv.astype(int)

# ======== Enkripsi ========

def encrypt(plaintext: str, key: str) -> str:
    """
    Enkripsi Hill Cipher
    key: string angka dipisahkan koma (contoh: "17,17,5,21,18,21,2,2,19")
    """
    key_numbers = [int(x) for x in re.findall(r'\d+', key)]
    n = int(len(key_numbers) ** 0.5)

    if n * n != len(key_numbers):
        raise ValueError("Jumlah elemen kunci harus merupakan kuadrat sempurna (2x2, 3x3, dst).")

    key_matrix = np.array(key_numbers).reshape(n, n)

    nums = text_to_numbers(plaintext)
    if len(nums) % n != 0:
        nums += [0] * (n - len(nums) % n)  # padding Z (0)

    chunks = chunk_list(nums, n)
    result = []
    for block in chunks:
        vector = np.array(block)
        enc = np.dot(key_matrix, vector) % 26
        result.extend(enc)
    
    

    return numbers_to_text(result)


# ======== Dekripsi ========

def decrypt(ciphertext: str, key: str) -> str:
    key_numbers = [int(x) for x in re.findall(r'\d+', key)]
    n = int(len(key_numbers) ** 0.5)
    if n * n != len(key_numbers):
        raise ValueError("Jumlah elemen kunci harus merupakan kuadrat sempurna (2x2, 3x3, dst).")

    key_matrix = np.array(key_numbers).reshape(n, n)
    inv_matrix = mod_inverse_matrix(key_matrix, 26)

    nums = text_to_numbers(ciphertext)
    chunks = chunk_list(nums, n)
    result = []

    for block in chunks:
        vector = np.array(block)
        dec = np.dot(inv_matrix, vector) % 26
        result.extend(dec)

    return numbers_to_text(result).rstrip('X')


