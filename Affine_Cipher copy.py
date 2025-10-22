import tkinter as tk
from tkinter import messagebox

# Fungsi mencari invers modulo
def mod_inverse(a, m):
    a = a % m
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    return None

# Fungsi enkripsi
def affine_encrypt(text, a, b):
    result = ""
    for char in text.upper():
        if char.isalpha():
            x = ord(char) - ord('A')
            y = (a * x + b) % 26
            result += chr(y + ord('A'))
        else:
            result += char
    return result

# Fungsi dekripsi
def affine_decrypt(cipher, a, b):
    result = ""
    a_inv = mod_inverse(a, 26)
    if a_inv is None:
        raise ValueError("a tidak punya invers modulo 26")

    for char in cipher.upper():
        if char.isalpha():
            y = ord(char) - ord('A')
            x = (a_inv * (y - b)) % 26
            result += chr(x + ord('A'))
        else:
            result += char
    return result

# Fungsi tombol enkripsi
def encrypt_text():
    try:
        text = entry_text.get()
        a = int(entry_a.get())
        b = int(entry_b.get())
        cipher = affine_encrypt(text, a, b)
        output_text.set(cipher)
    except Exception as e:
        messagebox.showerror("Error", str(e))

# Fungsi tombol dekripsi
def decrypt_text():
    try:
        text = entry_text.get()
        a = int(entry_a.get())
        b = int(entry_b.get())
        plain = affine_decrypt(text, a, b)
        output_text.set(plain)
    except Exception as e:
        messagebox.showerror("Error", str(e))


# ================= GUI =================
root = tk.Tk()
root.title("Affine Cipher App")
root.geometry("400x300")

# Input teks
tk.Label(root, text="Teks:").pack()
entry_text = tk.Entry(root, width=40)
entry_text.pack()

# Input kunci a
tk.Label(root, text="Kunci a (relatif prima dengan 26):").pack()
entry_a = tk.Entry(root, width=10)
entry_a.pack()

# Input kunci b
tk.Label(root, text="Kunci b (0-25):").pack()
entry_b = tk.Entry(root, width=10)
entry_b.pack()

# Tombol
tk.Button(root, text="Enkripsi", command=encrypt_text).pack(pady=5)
tk.Button(root, text="Dekripsi", command=decrypt_text).pack(pady=5)

# Output
output_text = tk.StringVar()
tk.Label(root, text="Hasil:").pack()
tk.Entry(root, textvariable=output_text, width=40).pack()

root.mainloop()
