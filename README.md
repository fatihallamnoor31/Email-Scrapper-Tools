# 📧 Email Scraper Tool 🕷️

Alat baris perintah (*CLI*) berbasis Python yang ringan dan cepat untuk merayapi (*crawling*) tautan serta mengekstrak alamat email dari sebuah website secara otomatis. Cocok digunakan untuk keperluan OSINT (*Open-Source Intelligence*), riset keamanan, maupun pengumpulan data publik.

---

## ✨ Fitur Utama
* 🔍 **Ekstraksi Otomatis:** Menggunakan pola *Regular Expression (Regex)* untuk mendeteksi dan mengumpulkan format alamat email yang valid dari kode sumber halaman.
* 🕸️ **Crawling Berbasis Antrean:** Memanfaatkan struktur `deque` untuk menelusuri tautan internal maupun eksternal secara berurutan[cite: 1].
* 🛑 **Kontrol Batas Halaman:** Pengguna dapat menentukan batas maksimal halaman yang akan dipindai agar proses tetap terkendali[cite: 1].
* 🛡️ **Custom User-Agent & Timeout:** Dilengkapi header `User-Agent` standar browser dan batas waktu koneksi (*timeout*) untuk menghindari pemblokiran dasar atau proses yang menggantung[cite: 1].
* ⚡ **Interupsi Aman:** Mendukung penghentian proses kapan saja (`Ctrl + C`) tanpa menghilangkan hasil email yang sudah terkumpul sebelumnya[cite: 1].

---

## 🛠️ Prasyarat & Instalasi

Pastikan **Python 3** sudah terpasang di sistem kamu. Instal pustaka yang dibutuhkan menggunakan `pip`:

```bash
pip install requests beautifulsoup4

🚀 Cara Penggunaan
Clone repositori ini:

Bash
git clone [https://github.com/username-kamu/nama-repo.git](https://github.com/username-kamu/nama-repo.git)
cd nama-repo
Jalankan skrip:

Bash
python3 emailscrapper.py
Masukkan input yang diminta:

URL Target: Masukkan URL lengkap beserta protokolnya (contoh: https://example.com)[cite: 1].

Batas Halaman: Masukkan angka maksimal halaman yang ingin dipindai (contoh: 20)[cite: 1].
