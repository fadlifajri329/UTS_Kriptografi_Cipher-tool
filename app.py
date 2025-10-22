from flask import Flask, render_template, request, jsonify
from io import BytesIO
import base64
import os

# ========== Import Cipher Modules ==========
from vigenere_cipher import (
    vigenere_encrypt, vigenere_decrypt,
    encrypt_bytes, decrypt_bytes
)
from autokey_vigenere import encrypt as autokey_encrypt, decrypt as autokey_decrypt
from Affine_Cipher import encrypt as affine_encrypt, decrypt as affine_decrypt
from PlayFair_Cipher import encrypt as playfair_encrypt, decrypt as playfair_decrypt
from Super_Encryption import encrypt as super_encrypt, decrypt as super_decrypt
from Extended_Vigenere import (
    encrypt as extvig_encrypt,
    decrypt as extvig_decrypt,
    encrypt_bytes as extvig_encrypt_bytes,
    decrypt_bytes as extvig_decrypt_bytes
)
from Hill_Cipher import encrypt as hill_encrypt, decrypt as hill_decrypt



# ===========================================

app = Flask(__name__)

# Folder hasil penyimpanan file terenkripsi/dekripsi
RESULT_DIR = r"D:\Semester7\Kripto\UTS\vigenere_app\result"
os.makedirs(RESULT_DIR, exist_ok=True)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/process_text', methods=['POST'])
def process_text():
    """
    Proses teks untuk enkripsi/dekripsi.
    Semua cipher menggunakan struktur: encrypt(text, key) / decrypt(text, key)
    """
    text = request.form['text']
    key = request.form['key']
    cipher = request.form['cipher']
    mode = request.form['mode']

    try:
        # ================== PILIH CIPHER ==================
        if cipher == "vigenere":
            result = vigenere_encrypt(text, key) if mode == 'encrypt' else vigenere_decrypt(text, key)

        elif cipher in ["autokey_vigenere", "auto_vigenere"]:
            result = autokey_encrypt(text, key) if mode == 'encrypt' else autokey_decrypt(text, key)

        elif cipher == "affine":
            result = affine_encrypt(text, key) if mode == 'encrypt' else affine_decrypt(text, key)

        elif cipher == "playfair":
            result = playfair_encrypt(text, key) if mode == 'encrypt' else playfair_decrypt(text, key)

        elif cipher == "hill":
            result = hill_encrypt(text, key) if mode == 'encrypt' else hill_decrypt(text, key)

        elif cipher == "super_encryption":
            result = super_encrypt(text, key) if mode == 'encrypt' else super_decrypt(text, key)

        elif cipher == "extended_vigenere":
            result = extvig_encrypt(text, key) if mode == 'encrypt' else extvig_decrypt(text, key)

        else:
            result = f"[Cipher '{cipher}' belum diimplementasikan]"
        # ==================================================
    except Exception as e:
        result = f"[Error: {e}]"

    b64 = base64.b64encode(result.encode('latin-1', errors='ignore')).decode()
    return jsonify({'result': result, 'base64': b64})


@app.route('/process_file', methods=['POST'])
def process_file():
    """
    Proses file upload untuk enkripsi/dekripsi.
    Simpan hasil otomatis ke folder result/<cipher>/
    """
    file = request.files['file']
    key = request.form['key']
    cipher = request.form['cipher']
    mode = request.form['mode']
    data = file.read()

    try:
        # ==== Teks-based Cipher ====
        if cipher in ["autokey_vigenere", "auto_vigenere", "affine", "playfair", "super_encryption"]:
            try:
                text = data.decode('utf-8')
            except UnicodeDecodeError:
                return jsonify({'error': 'File bukan teks UTF-8, tidak dapat diproses.'}), 400

            if cipher in ["autokey_vigenere", "auto_vigenere"]:
                result_text = autokey_encrypt(text, key) if mode == 'encrypt' else autokey_decrypt(text, key)
            elif cipher == "affine":
                result_text = affine_encrypt(text, key) if mode == 'encrypt' else affine_decrypt(text, key)
            elif cipher == "playfair":
                result_text = playfair_encrypt(text, key) if mode == 'encrypt' else playfair_decrypt(text, key)
            elif cipher == "super_encryption":
                result_text = super_encrypt(text, key) if mode == 'encrypt' else super_decrypt(text, key)
            elif cipher == "extended_vigenere":
                result_bytes = extvig_encrypt_bytes(data, key) if mode == 'encrypt' else extvig_decrypt_bytes(data, key)
            elif cipher == "hill":
                try:
                    text = data.decode('utf-8')
                except UnicodeDecodeError:
                    return jsonify({'error': 'File bukan teks UTF-8, tidak dapat diproses.'}), 400
                result_text = hill_encrypt(text, key) if mode == 'encrypt' else hill_decrypt(text, key)
                result_bytes = result_text.encode('utf-8')

            else:
                result_text = text
            result_bytes = result_text.encode('utf-8')

        # ==== Byte-based Cipher ====
        elif cipher == "vigenere":
            result_bytes = encrypt_bytes(data, key) if mode == 'encrypt' else decrypt_bytes(data, key)

        else:
            result_bytes = data

        # ==== Simpan hasil ke folder ====
        cipher_folder = os.path.join(RESULT_DIR, cipher)
        os.makedirs(cipher_folder, exist_ok=True)

        filename, ext = os.path.splitext(str(file.filename or "output"))
        suffix = "_enc" if mode == "encrypt" else "_dec"
        output_path = os.path.join(cipher_folder, f"{filename}{suffix}.txt")

        with open(output_path, "wb") as f:
            f.write(result_bytes)

        # (Opsional) Buka folder hasil secara otomatis di Windows
        # os.startfile(cipher_folder)

        return jsonify({
            "message": f"File berhasil disimpan di: {output_path}",
            "path": output_path
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 400


if __name__ == '__main__':
    app.run(debug=True)
