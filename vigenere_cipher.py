import base64
import string

ALPHABET = string.ascii_uppercase

def clean_text(text):
    return ''.join(ch for ch in text.upper() if ch in ALPHABET)

def vigenere_encrypt(plaintext, key):
    plaintext = clean_text(plaintext)
    key = clean_text(key)
    if not plaintext or not key:
        return ""
    ciphertext = []
    for i, ch in enumerate(plaintext):
        p = ALPHABET.index(ch)
        k = ALPHABET.index(key[i % len(key)])
        ciphertext.append(ALPHABET[(p + k) % 26])
    return ''.join(ciphertext)

def vigenere_decrypt(ciphertext, key):
    ciphertext = clean_text(ciphertext)
    key = clean_text(key)
    if not ciphertext or not key:
        return ""
    plaintext = []
    for i, ch in enumerate(ciphertext):
        c = ALPHABET.index(ch)
        k = ALPHABET.index(key[i % len(key)])
        plaintext.append(ALPHABET[(c - k) % 26])
    return ''.join(plaintext)

def encrypt_bytes(data: bytes, key: str) -> bytes:
    key_bytes = key.encode('utf-8')
    return bytes((b + key_bytes[i % len(key_bytes)]) % 256 for i, b in enumerate(data))

def decrypt_bytes(data: bytes, key: str) -> bytes:
    key_bytes = key.encode('utf-8')
    return bytes((b - key_bytes[i % len(key_bytes)]) % 256 for i, b in enumerate(data))

def encode_base64(data: bytes) -> str:
    return base64.b64encode(data).decode('utf-8')

def decode_base64(s: str) -> bytes:
    return base64.b64decode(s)
