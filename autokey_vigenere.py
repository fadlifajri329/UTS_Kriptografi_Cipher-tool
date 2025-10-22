#!/usr/bin/env python3
"""
autokey_vigenere.py

Auto-Key Vigenere Cipher (A-Z, 26-letter alphabet).
- Non-letter characters are preserved (not encrypted) and do NOT consume key characters.
- Case is preserved (upper/lower).
- Key must be alphabetic.
"""

import argparse
import sys
from typing import Tuple

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
ALPHA_SET = set(ALPHABET)


def normalize_key(key: str) -> str:
    """Return uppercase letters-only key. Raise ValueError if no letters."""
    k = "".join([c.upper() for c in key if c.isalpha()])
    if not k:
        raise ValueError("Key must contain at least one alphabetic character (A-Z).")
    return k


def _letter_to_index(c: str) -> int:
    return ord(c.upper()) - ord('A')


def _index_to_letter(i: int, is_upper: bool) -> str:
    ch = chr((i % 26) + ord('A'))
    return ch if is_upper else ch.lower()


def encrypt(plaintext: str, key: str) -> str:
    """
    Auto-Key Vigenere Encryption.
    - key: initial keyword (letters only, case-insensitive)
    - plaintext: string (may contain non-letters)
    """
    key_stream = list(normalize_key(key))  # list of uppercase letters
    ciphertext_chars = []
    ks_pos = 0  # position within key_stream

    for ch in plaintext:
        if ch.isalpha():
            key_char = key_stream[ks_pos]
            p_idx = _letter_to_index(ch)
            k_idx = _letter_to_index(key_char)
            c_idx = (p_idx + k_idx) % 26
            ciphertext_chars.append(_index_to_letter(c_idx, ch.isupper()))
            # append plaintext letter (uppercase) to the key stream (auto-key)
            key_stream.append(ch.upper())
            ks_pos += 1
        else:
            # non-alpha preserved and does not consume key stream
            ciphertext_chars.append(ch)

    return "".join(ciphertext_chars)


def decrypt(ciphertext: str, key: str) -> str:
    """
    Auto-Key Vigenere Decryption.
    - key: initial keyword (letters only, case-insensitive)
    - ciphertext: string (may contain non-letters)
    """
    key_stream = list(normalize_key(key))
    plaintext_chars = []
    ks_pos = 0

    for ch in ciphertext:
        if ch.isalpha():
            key_char = key_stream[ks_pos]
            c_idx = _letter_to_index(ch)
            k_idx = _letter_to_index(key_char)
            p_idx = (c_idx - k_idx) % 26
            p_ch = _index_to_letter(p_idx, ch.isupper())
            plaintext_chars.append(p_ch)
            # append recovered plaintext letter (uppercase) to key stream for future
            key_stream.append(p_ch.upper())
            ks_pos += 1
        else:
            plaintext_chars.append(ch)

    return "".join(plaintext_chars)


def process_stdio(args) -> None:
    if args.infile == "-":
        data = sys.stdin.read()
    else:
        with open(args.infile, "r", encoding=args.encoding) as f:
            data = f.read()

    if args.mode == "enc":
        out = encrypt(data, args.key)
    else:
        out = decrypt(data, args.key)

    if args.outfile:
        with open(args.outfile, "w", encoding=args.encoding) as f:
            f.write(out)
    else:
        sys.stdout.write(out)


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Auto-Key Vigenere Cipher (A-Z). Non-letters preserved."
    )
    parser.add_argument("mode", choices=["enc", "dec"], help="enc = encrypt, dec = decrypt")
    parser.add_argument("key", help="Initial key (keyword). Must contain letters A-Z.")
    parser.add_argument(
        "-i", "--infile",
        default="-",
        help="Input file path (default: stdin). Use '-' for stdin."
    )
    parser.add_argument(
        "-o", "--outfile",
        default=None,
        help="Output file path (default: stdout)."
    )
    parser.add_argument(
        "--encoding",
        default="utf-8",
        help="File encoding for text files (default: utf-8)."
    )

    args = parser.parse_args(argv)

    try:
        # validate key now
        normalize_key(args.key)
    except ValueError as e:
        print("ERROR:", e, file=sys.stderr)
        sys.exit(2)

    # process
    try:
        process_stdio(args)
    except FileNotFoundError as e:
        print("ERROR: file not found:", e, file=sys.stderr)
        sys.exit(3)
    except Exception as e:
        print("ERROR:", e, file=sys.stderr)
        sys.exit(4)


if __name__ == "__main__":
    main()
