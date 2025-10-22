"""
Affine Cipher (A-Z, 26 huruf alfabet)
- Hanya huruf A-Z (case-insensitive)
- Non-huruf dipertahankan (tidak terenkripsi)
- Kunci: dua angka (a,b) dengan syarat gcd(a,26)=1
"""

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def mod_inverse(a, m=26):
    """Cari invers modular a mod m"""
    a = a % m
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    raise ValueError(f"Tidak ada invers modular untuk a={a} mod {m}")


def _letter_to_index(ch: str) -> int:
    return ord(ch.upper()) - ord('A')


def _index_to_letter(i: int, is_upper: bool) -> str:
    ch = chr((i % 26) + ord('A'))
    return ch if is_upper else ch.lower()


def encrypt(plaintext: str, key: str) -> str:
    """
    Enkripsi Affine Cipher
    key = 'a,b' contoh: '5,8'
    """
    try:
        a, b = map(int, key.split(','))
    except Exception:
        raise ValueError("Kunci harus dalam format 'a,b' (contoh: 5,8)")

    ciphertext = []
    for ch in plaintext:
        if ch.isalpha():
            x = _letter_to_index(ch)
            y = (a * x + b) % 26
            ciphertext.append(_index_to_letter(y, ch.isupper()))
        else:
            ciphertext.append(ch)
    return ''.join(ciphertext)


def decrypt(ciphertext: str, key: str) -> str:
    """Dekripsi Affine Cipher"""
    try:
        a, b = map(int, key.split(','))
    except Exception:
        raise ValueError("Kunci harus dalam format 'a,b' (contoh: 5,8)")

    a_inv = mod_inverse(a, 26)
    plaintext = []
    for ch in ciphertext:
        if ch.isalpha():
            y = _letter_to_index(ch)
            x = (a_inv * (y - b)) % 26
            plaintext.append(_index_to_letter(x, ch.isupper()))
        else:
            plaintext.append(ch)
    return ''.join(plaintext)
