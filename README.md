# SIAK El Rahma — Sistem Informasi Administrasi LDK

Dashboard administrasi untuk **Lembaga Dakwah Kampus El Rahma**.

## Fitur Utama

| Modul             | Deskripsi                                      |
|-------------------|------------------------------------------------|
| Dashboard         | Ringkasan statistik & agenda mendatang         |
| Surat Masuk       | CRUD surat masuk + status penanganan           |
| Surat Keluar      | CRUD surat keluar + status pengiriman          |
| Kalender Agenda   | Kalender interaktif (FullCalendar) + daftar    |
| Nomor Sertifikat  | Penomoran & pencatatan sertifikat kegiatan     |
| Data Proposal     | Manajemen proposal beserta anggaran & status   |
| Data Anggota      | Data keanggotaan & jabatan divisi              |

## Instalasi & Menjalankan

```bash
# 1. Clone / ekstrak project
cd siak-elrahma

# 2. Buat virtual environment
python -m venv venv
source venv/bin/activate       # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Jalankan aplikasi
python app.py
```

Buka browser: **http://localhost:5000**

## Warna & Desain
- Tema: Coklat hangat `#2C1810` & Kuning keemasan `#D4A017`
- Font: Playfair Display (heading) + Nunito (body)
- Responsif untuk mobile, tablet, dan desktop

## Catatan
Data tersimpan **in-memory** (akan reset saat server restart).
Untuk produksi, tambahkan database (SQLite/PostgreSQL) menggunakan SQLAlchemy.
