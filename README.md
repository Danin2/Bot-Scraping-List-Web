# Bot Scraping List Web

Bot otomatis berbasis **Selenium** untuk mengecek posisi/ranking sebuah website di hasil pencarian Google berdasarkan daftar keyword yang diberikan.

## Deskripsi

Bot ini akan:
1. Membaca daftar keyword dan target URL dari file `data.txt`
2. Membuka Google Chrome secara otomatis
3. Mencari setiap keyword di Google (hingga 10 halaman)
4. Mendeteksi apakah website target muncul di hasil pencarian
5. Menyimpan hasilnya ke file `result.csv`

## Contoh Output

| Query | Result |
|---|---|
| Pabrik Batik Sukoharjo | Page 1 |
| Pabrik Batik Sragen | Page 2 |
| Pabrik Batik XYZ | Not Found |

---

## Requirements

- **Python 3.x** (sudah termasuk di project ini sebagai virtual environment)
- **Google Chrome** — harus sudah terinstall di PC kamu
- **ChromeDriver** — sudah tersedia di folder `Bot List Web/`

> **Penting:** Versi ChromeDriver **harus sama** dengan versi Google Chrome kamu.
> Cek versi Chrome di `chrome://settings/help`, lalu download ChromeDriver yang sesuai di:
> https://chromedriver.chromium.org/downloads

---

## Instalasi

Project ini sudah include virtual environment Python. Kamu hanya perlu install library `selenium`:

```bash
# Pastikan kamu di root folder project
cd "d:\projects\Bot List Web"

# Install selenium ke venv yang ada
.\python.exe -m pip install selenium
```

---

## Format File data.txt

Isi file `data.txt` dengan format satu baris per keyword:

```
keyword pencarian,https://websitekamu.com
keyword lain,https://websitelain.com
```

Pisahkan keyword dan URL dengan koma (`,`).

**Contoh nyata:**

```
Pabrik Batik Sukoharjo,https://batikputrabengawan.co.id
Pabrik Batik Wonogiri,https://batikputrabengawan.co.id
Pabrik Batik Sragen,https://batikputrabengawan.co.id
```

---

## Cara Menjalankan

```bash
# 1. Masuk ke folder script
cd "d:\projects\Bot List Web\Bot List Web"

# 2. Jalankan bot menggunakan Python dari venv
..\python.exe List.py
```

Bot akan membuka Chrome secara otomatis, lalu mulai melakukan pencarian satu per satu.

---

## Output

Hasil akan tersimpan di file `result.csv` dengan format:

```
Query;Result
Pabrik Batik Sukoharjo;Page 1
Pabrik Batik Sragen;Page 2
Pabrik Batik XYZ;Not Found
```

- **Page N** — website ditemukan di halaman ke-N Google
- **Not Found** — website tidak ditemukan dalam 10 halaman pencarian

---

## Catatan Penting

- Bot akan **berhenti otomatis** jika terdeteksi CAPTCHA dan meminta kamu menyelesaikannya secara manual.
- Gunakan dengan bijak. Scraping Google terlalu agresif bisa menyebabkan IP kamu diblokir sementara.
- Jangan jalankan terlalu banyak query sekaligus dalam waktu singkat.

---

## Struktur Project

```
Bot List Web/
+-- Bot List Web/
|   +-- List.py            # Script utama bot
|   +-- data.txt           # Daftar keyword dan URL target
|   +-- result.csv         # Hasil output (auto-generated)
|   +-- chromedriver.exe   # Driver untuk Selenium
+-- python.exe             # Python interpreter (venv)
+-- Scripts/               # pip, dll (venv)
+-- Lib/                   # Library Python (venv)
+-- .gitignore
+-- README.md
```
