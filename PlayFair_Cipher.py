"""
Playfair Cipher (A–Z, tanpa huruf J)
- Non-huruf diabaikan
- Huruf ganda diganti X
- Kunci: kata atau frasa (string)
"""

ALPHABET = "ABCDEFGHIKLMNOPQRSTUVWXYZ"  # tanpa J


def generate_key_matrix(key: str):
    key = key.upper().replace("J", "I")
    matrix = []
    used = set()

    for char in key:
        if char.isalpha() and char not in used:
            used.add(char)
            matrix.append(char)

    for char in ALPHABET:
        if char not in used:
            matrix.append(char)

    return [matrix[i:i + 5] for i in range(0, 25, 5)]


def find_position(matrix, char):
    for row in range(5):
        for col in range(5):
            if matrix[row][col] == char:
                return row, col
    raise ValueError(f"Character '{char}' tidak ditemukan di matriks Playfair")


def process_text(text):
    """Format plainteks menjadi pasangan huruf"""
    text = text.upper().replace("J", "I")
    pairs = []
    i = 0
    while i < len(text):
        if not text[i].isalpha():
            i += 1
            continue
        a = text[i]
        b = 'X'
        if i + 1 < len(text):
            j = i + 1
            while j < len(text) and not text[j].isalpha():
                j += 1
            if j < len(text):
                b = text[j]
                if a == b:
                    b = 'X'
                    i = j  # hanya geser satu
                else:
                    i = j
            else:
                b = 'X'
                i = j
        pairs.append(a + b)
        i += 1
    return pairs


def encrypt(plaintext: str, key: str) -> str:
    matrix = generate_key_matrix(key)
    pairs = process_text(plaintext)
    result = ""

    for pair in pairs:
        a, b = pair[0], pair[1]
        row_a, col_a = find_position(matrix, a)
        row_b, col_b = find_position(matrix, b)

        if row_a == row_b:
            result += matrix[row_a][(col_a + 1) % 5]
            result += matrix[row_b][(col_b + 1) % 5]
        elif col_a == col_b:
            result += matrix[(row_a + 1) % 5][col_a]
            result += matrix[(row_b + 1) % 5][col_b]
        else:
            result += matrix[row_a][col_b]
            result += matrix[row_b][col_a]

    return result


def decrypt(ciphertext: str, key: str) -> str:
    matrix = generate_key_matrix(key)
    ciphertext = ciphertext.upper().replace("J", "I")
    result = ""

    for i in range(0, len(ciphertext), 2):
        a, b = ciphertext[i], ciphertext[i + 1]
        row_a, col_a = find_position(matrix, a)
        row_b, col_b = find_position(matrix, b)

        if row_a == row_b:
            result += matrix[row_a][(col_a - 1) % 5]
            result += matrix[row_b][(col_b - 1) % 5]
        elif col_a == col_b:
            result += matrix[(row_a - 1) % 5][col_a]
            result += matrix[(row_b - 1) % 5][col_b]
        else:
            result += matrix[row_a][col_b]
            result += matrix[row_b][col_a]

    return result
