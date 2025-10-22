# UTS Kriptografi Cipher Tool

## Deskripsi
Aplikasi web berbasis **Flask (Python)** untuk melakukan **enkripsi dan dekripsi berbagai algoritma kriptografi klasik**, seperti:
- Vigenère Cipher (Standar)
- Auto-Key Vigenère Cipher
- Extended Vigenère Cipher
- Affine Cipher
- Playfair Cipher
- Hill Cipher
- Super Encryption (Extended Vigenere + Transposisi Kolom)

Aplikasi ini dikembangkan sebagai bagian dari **Ujian Tengah Semester (UTS) Mata Kuliah Kriptografi**  
Program Studi **Teknik Informatika – Universitas Siliwangi**.

---

## Anggota Kelompok
| Nama | NPM |
|------|-----|
| Rully Adrian | 227006094 |
| Fadli Fajri | 227006097 |
| Yoga Fahrizal | 227006109 |

---

## Fitur Utama
✅ Mendukung enkripsi dan dekripsi teks maupun file  
✅ Menyimpan hasil enkripsi otomatis ke folder `result/`  
✅ Tampilan web interaktif dan responsif menggunakan TailwindCSS  
✅ Dapat mengenkripsi karakter ASCII penuh (pada Extended Vigenere)  
✅ Menggabungkan dua metode pada Super Encryption (Substitusi + Transposisi)  

---

## Cara Menjalankan Aplikasi

### 1️ Persiapan
Pastikan Python sudah terinstal (minimal versi 3.8).  
Lalu install dependensi:
```
pip install flask numpy
```
### 2️ Jalankan Aplikasi
Masuk ke folder project:
```
cd UTS_Kriptografi_Cipher-tool
```
Kemudian jalankan:
```
python app.py
```
### 3️ Akses dari Browser
Setelah dijalankan, buka alamat berikut di browser:

http://127.0.0.1:5000/

---

## Struktur Folder
UTS_Kriptografi_Cipher-tool/
├── app.py
├── templates/
│   └── index.html
├── Affine_Cipher.py
├── PlayFair_Cipher.py
├── Hill_Cipher.py
├── autokey_vigenere.py
├── Extended_Vigenere.py
├── vigenere_cipher.py
├── Super_Encryption.py
└── result/
    ├── affine/
    ├── playfair/
    ├── hill/
    ├── super_encryption/
    └── extended_vigenere/

---

## Cara Penggunaan
1. Jalankan aplikasi dan buka di browser.  
2. Pilih jenis cipher pada menu **Cipher**:
   - Vigenère
   - Auto-Key
   - Affine
   - Playfair
   - Hill
   - Extended Vigenere
   - Super Encryption
3. Masukkan teks dan kunci sesuai format:
   - Affine: a,b → contoh 5,8
   - Hill: 17,17,5,21,18,21,2,2,19
   - Super Encryption: hello,world
4. Klik Encrypt atau Decrypt.
5. Hasil akan tampil di kolom Result dan disimpan otomatis di folder:
   result/<nama_cipher>/

---

## Catatan
- Huruf J pada Playfair digabung dengan I.  
- Hill Cipher hanya valid jika determinan matriks kunci memiliki invers modulo 26.  
- Folder result/ akan dibuat otomatis saat aplikasi dijalankan.  
- Extended Vigenere dan Super Encryption dapat digunakan untuk mengenkripsi file teks, gambar, audio, atau database.  

---
## Hasil Pengujian Cipher

| No. | Spesifikasi Cipher | Berhasil | Kurang Berhasil | Keterangan |
|:---:|:-------------------|:---------:|:----------------:|:-----------|
| 1 | Vigenere Cipher standar (26 huruf alfabet) | ✓ |  |  |
| 2 | Varian Vigenere Cipher standar (26 huruf alfabet): Auto-Key Vigenere Cipher | ✓ |  |  |
| 3 | Extended Vigenere Cipher (256 karakter ASCII) | ✓ |  |  |
| 4 | Playfair Cipher (26 huruf alfabet) | ✓ |  |  |
| 5 | Affine Cipher (26 huruf alfabet) | ✓ |  |  |
| 6 | Hill Cipher (26 huruf alfabet) |  | ✓ | Tidak bisa melakukan dekripsi |
| 7 | Super Enkripsi |  | ✓ | Tidak bisa melakukan dekripsi |

---

## Lisensi
Proyek ini dibuat untuk keperluan akademik:  
**Ujian Tengah Semester (UTS) – Mata Kuliah Kriptografi, Universitas Siliwangi (2025).**

---

### Dikembangkan oleh  
> Rully Adrian • Fadli Fajri • Yoga Fahrizal  
> Fakultas Teknik – Informatika  
> Universitas Siliwangi
