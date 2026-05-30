# 🔐 UTS Kriptografi

## Implementasi Enkripsi dan Dekripsi File Menggunakan Algoritma AES (Advanced Encryption Standard)

Program ini merupakan implementasi algoritma AES (Advanced Encryption Standard) menggunakan bahasa Python dan library PyCryptodome untuk melakukan proses enkripsi dan dekripsi file teks (TXT).

---

## 👨‍🎓 Identitas Mahasiswa

| Keterangan | Data |
|------------|------|
| Nama | Alwan Farras A. |
| NIM | 105841122824 |
| Kelas | 4G Informatika |
| Mata Kuliah | Kriptografi |
| Universitas | Universitas Muhammadiyah Makassar |

---

## 📖 Deskripsi Program

Aplikasi ini dibuat untuk memenuhi tugas Ujian Tengah Semester (UTS) Mata Kuliah Kriptografi.

Program mampu:

- Mengenkripsi file menggunakan algoritma AES
- Mendekripsi file menggunakan password yang benar
- Menjaga kerahasiaan data dengan mengubah plaintext menjadi ciphertext
- Mengembalikan ciphertext menjadi plaintext melalui proses dekripsi

---

## ⚙️ Teknologi yang Digunakan

- Python 3.x
- PyCryptodome
- AES-256
- CBC (Cipher Block Chaining)

---

## ✨ Fitur Program

✅ Encrypt File

✅ Decrypt File

✅ Password / Key Protection

✅ AES-256 Encryption

✅ File TXT Support

---

## 📂 Struktur Project

```text
.
├── aes_file_encryption.py
├── data.txt
├── README.md
```

---

## 🚀 Cara Menjalankan Program

### 1. Install Library

```bash
pip install pycryptodome
```

### 2. Jalankan Program

```bash
python aes_file_encryption.py
```

---

## 🔒 Cara Kerja Program

1. Pengguna memilih file yang akan dienkripsi.
2. Pengguna memasukkan password sebagai key.
3. Program menghasilkan key AES-256 menggunakan password.
4. File diubah menjadi ciphertext menggunakan mode CBC.
5. Untuk membaca kembali file, pengguna harus melakukan dekripsi menggunakan password yang sama.

---

## 📸 Hasil Pengujian

### File Sebelum Enkripsi

Data masih berada dalam bentuk plaintext dan dapat dibaca secara langsung.

### File Setelah Enkripsi

Data berubah menjadi ciphertext sehingga tidak dapat dipahami tanpa proses dekripsi.

### File Setelah Dekripsi

Data kembali ke bentuk semula setelah menggunakan password yang benar.

---

## 📚 Analisis Singkat

AES merupakan algoritma kriptografi simetris yang menggunakan satu kunci untuk proses enkripsi dan dekripsi. Pada implementasi ini digunakan AES-256 dengan mode CBC yang memberikan tingkat keamanan tinggi dan banyak digunakan pada sistem keamanan modern.

---

## 📝 Repository

Tugas UTS Mata Kuliah Kriptografi Tahun 2026.

---

⭐ Implementasi AES File Encryption menggunakan Python dan PyCryptodome.
