"""
Extended Vigenere Cipher
------------------------
Bekerja pada seluruh karakter ASCII (0–255).
Kompatibel dengan format:
    encrypt(plaintext, key)
    decrypt(ciphertext, key)

Cocok digunakan untuk teks atau file biner.
"""

import base64

# ===== FUNGSI DASAR =====
def extended_vigenere_encrypt(plaintext: str, key: str) -> bytes:
    """
    Enkripsi plaintext menjadi bytes (0–255)
    """
    key_bytes = key.encode('utf-8')
    text_bytes = plaintext.encode('utf-8')
    result = bytearray()

    for i in range(len(text_bytes)):
        result.append((text_bytes[i] + key_bytes[i % len(key_bytes)]) % 256)

    return bytes(result)


def extended_vigenere_decrypt(cipher_bytes: bytes, key: str) -> str:
    """
    Dekripsi bytes hasil enkripsi kembali ke teks
    """
    key_bytes = key.encode('utf-8')
    result = bytearray()

    for i in range(len(cipher_bytes)):
        result.append((cipher_bytes[i] - key_bytes[i % len(key_bytes)]) % 256)

    return bytes(result).decode('utf-8', errors='ignore')


# ===== WRAPPER UNTUK APLIKASI =====
def encrypt(plaintext: str, key: str) -> str:
    """
    Enkripsi teks → hasil base64 agar aman ditampilkan di web
    """
    encrypted_bytes = extended_vigenere_encrypt(plaintext, key)
    encoded = base64.b64encode(encrypted_bytes).decode('utf-8')
    return encoded


def decrypt(ciphertext: str, key: str) -> str:
    """
    Dekripsi teks dari base64 → plaintext asli
    """
    try:
        cipher_bytes = base64.b64decode(ciphertext.encode('utf-8'))
    except Exception:
        # Jika input bukan base64, coba pakai Latin-1 biasa
        cipher_bytes = ciphertext.encode('latin-1', errors='ignore')

    plaintext = extended_vigenere_decrypt(cipher_bytes, key)
    return plaintext


# ===== UNTUK FILE BYTES (misal .jpg, .pdf, dll) =====
def encrypt_bytes(data: bytes, key: str) -> bytes:
    """
    Enkripsi data bytes secara langsung (tanpa base64)
    """
    key_bytes = key.encode('utf-8')
    result = bytearray()
    for i in range(len(data)):
        result.append((data[i] + key_bytes[i % len(key_bytes)]) % 256)
    return bytes(result)


def decrypt_bytes(data: bytes, key: str) -> bytes:
    """
    Dekripsi data bytes secara langsung (tanpa base64)
    """
    key_bytes = key.encode('utf-8')
    result = bytearray()
    for i in range(len(data)):
        result.append((data[i] - key_bytes[i % len(key_bytes)]) % 256)
    return bytes(result)

