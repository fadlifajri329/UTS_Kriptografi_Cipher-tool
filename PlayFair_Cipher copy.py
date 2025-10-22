# Playfair Cipher Implementation

def generate_key_matrix(key):
    key = key.upper().replace("J", "I")  # gabungkan I/J
    matrix = []
    used = set()

    for char in key:
        if char.isalpha() and char not in used:
            used.add(char)
            matrix.append(char)

    for char in "ABCDEFGHIKLMNOPQRSTUVWXYZ":  # tanpa J
        if char not in used:
            used.add(char)
            matrix.append(char)

    return [matrix[i:i+5] for i in range(0, 25, 5)]


def find_position(matrix, char):
    for row in range(5):
        for col in range(5):
            if matrix[row][col] == char:
                return row, col
    return None


def process_text(text):
    text = text.upper().replace("J", "I")
    processed = ""
    i = 0
    while i < len(text):
        a = text[i]
        if not a.isalpha():
            i += 1
            continue

        if i+1 < len(text):
            b = text[i+1]
            if a == b:
                processed += a + "X"
                i += 1
            else:
                processed += a + b
                i += 2
        else:
            processed += a + "X"
            i += 1
    return processed


def playfair_encrypt(text, matrix):
    text = process_text(text)
    result = ""

    for i in range(0, len(text), 2):
        a, b = text[i], text[i+1]
        row_a, col_a = find_position(matrix, a)
        row_b, col_b = find_position(matrix, b)

        if row_a == row_b:  # satu baris
            result += matrix[row_a][(col_a + 1) % 5]
            result += matrix[row_b][(col_b + 1) % 5]
        elif col_a == col_b:  # satu kolom
            result += matrix[(row_a + 1) % 5][col_a]
            result += matrix[(row_b + 1) % 5][col_b]
        else:  # bentuk persegi
            result += matrix[row_a][col_b]
            result += matrix[row_b][col_a]

    return result


def playfair_decrypt(cipher, matrix):
    result = ""

    for i in range(0, len(cipher), 2):
        a, b = cipher[i], cipher[i+1]
        row_a, col_a = find_position(matrix, a)
        row_b, col_b = find_position(matrix, b)

        if row_a == row_b:  # satu baris
            result += matrix[row_a][(col_a - 1) % 5]
            result += matrix[row_b][(col_b - 1) % 5]
        elif col_a == col_b:  # satu kolom
            result += matrix[(row_a - 1) % 5][col_a]
            result += matrix[(row_b - 1) % 5][col_b]
        else:  # bentuk persegi
            result += matrix[row_a][col_b]
            result += matrix[row_b][col_a]

    return result


# ==== Contoh penggunaan ====
key = "KRIPTO"
matrix = generate_key_matrix(key)

plaintext = "INFORMATIKA"
cipher = playfair_encrypt(plaintext, matrix)
decrypted = playfair_decrypt(cipher, matrix)

print("Key Matrix:")
for row in matrix:
    print(row)

print("\nPlaintext :", plaintext)
print("Ciphertext:", cipher)
print("Dekripsi  :", decrypted)
