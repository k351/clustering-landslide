# Sistem Clustering Wilayah Berdasarkan Dampak Tanah Longsor

Aplikasi web untuk mengelompokkan wilayah kabupaten/kota berdasarkan karakteristik dampak tanah longsor menggunakan algoritma **K-Medoids** dan **OPTICS**. Hasil analisis ditampilkan dalam bentuk ringkasan, tabel, grafik, dan peta.

## Tautan proyek

- **Repository GitHub:** [k351/clustering-landslide](https://github.com/k351/clustering-landslide)
- **Aplikasi online:** [Buka aplikasi Streamlit](https://clustering-landslide.streamlit.app/)
- **Manual penggunaan program:** [Manual_Book.pdf](data/Manual_Book.pdf)
- **Berkas instalasi dependensi:** [requirements.txt](requirements.txt)
- **Program utama:** [Home.py](Home.py)

## Platform program

Program ini merupakan aplikasi web berbasis **Python dan Streamlit**. Repository ini tidak menyediakan installer `.exe` atau aplikasi Android `.apk`; aplikasi dijalankan dari script Python dan dibuka melalui browser. Untuk menggunakan aplikasi, ikuti langkah instalasi di bawah.

## Kebutuhan

- Git
- Python **3.12**
- Database PostgreSQL yang sudah disiapkan untuk aplikasi (misalnya Neon)
- Konfigurasi koneksi database dan akses admin dari pengelola aplikasi

Koneksi database disimpan secara lokal di `.streamlit/secrets.toml` dan tidak disertakan di repository. Buat berkas tersebut dengan isi berikut, lalu ganti nilainya menggunakan kredensial database milik Anda:

```toml
connection_string = "postgresql://USER:PASSWORD@HOST:5432/DATABASE?sslmode=require"
```

Jangan unggah atau membagikan berkas `secrets.toml`. Aplikasi memerlukan koneksi database untuk memuat data aktif; akun admin juga harus tersedia di database.

## Instalasi dan menjalankan program

### Windows (PowerShell)

```powershell
git clone https://github.com/k351/clustering-landslide.git
cd clustering-landslide
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run Home.py
```

Setelah aplikasi berjalan, buka alamat lokal yang ditampilkan di terminal (biasanya `http://localhost:8501`) menggunakan browser.

Jika PowerShell menolak aktivasi virtual environment, jalankan perintah `streamlit run Home.py` melalui terminal yang sudah mengaktifkan environment, atau gunakan Command Prompt:

```bat
.venv\Scripts\activate.bat
```

### macOS atau Linux

```bash
git clone https://github.com/k351/clustering-landslide.git
cd clustering-landslide
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run Home.py
```

## Cara menggunakan

1. Pastikan koneksi database sudah diatur di `.streamlit/secrets.toml`.
2. Jalankan aplikasi dengan `streamlit run Home.py`.
3. Buka alamat lokal aplikasi di browser.
4. Pilih **Akses Tamu (Guest)** untuk menjelajahi data dan menjalankan analisis. Fitur pengelolaan dataset memerlukan akun Administrator.
5. Buka halaman **Clustering**, pilih metode dan parameter, lalu jalankan analisis.
6. Tinjau ringkasan, evaluasi, tabel, grafik, dan peta hasil clustering. Hasil dapat diunduh sebagai CSV.

Panduan langkah demi langkah tersedia di [Manual_Book.pdf](data/Manual_Book.pdf) dan di halaman **FAQ** pada aplikasi.

## Daftar berkas program

```text
clustering-landslide/
├── Home.py                    # Halaman utama, login, dan titik masuk aplikasi
├── requirements.txt           # Daftar dependensi Python untuk instalasi
├── components/
│   ├── auth.py                # Autentikasi dan koneksi database
│   ├── dataset_store.py       # Membaca dan menyimpan dataset
│   └── sidebar.py             # Navigasi halaman dan logout
├── pages/
│   ├── Clustering.py          # Analisis K-Medoids dan OPTICS
│   ├── Data.py                # Melihat dan mengelola dataset
│   ├── FAQ.py                 # FAQ dan unduhan manual
│   └── About.py               # Informasi aplikasi dan perancang
├── data/
│   ├── dataset_aktif.csv      # Dataset lokal
│   ├── Tanah Longsor.xls      # Dataset awal
│   ├── Indonesia_cities.geojson
│   ├── IRBI_Tanah_Longsor_Kabupaten_Kota_2018-2025.xlsx
│   └── Manual_Book.pdf        # Buku panduan program
└── images/                    # Gambar dan logo aplikasi
```

## Teknologi

Python, Streamlit, Pandas, NumPy, scikit-learn, scikit-learn-extra, Folium, dan PostgreSQL.
