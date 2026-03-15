from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class SuratMasuk(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nomor = db.Column(db.String(50), nullable=False)
    tanggal = db.Column(db.String(20), nullable=False)
    perihal = db.Column(db.String(200), nullable=False)
    pengirim = db.Column(db.String(100), nullable=False)
    status = db.Column(db.String(50), nullable=False)
    file_bukti = db.Column(db.String(255), nullable=True)

class SuratKeluar(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nomor = db.Column(db.String(50), nullable=False)
    tanggal = db.Column(db.String(20), nullable=False)
    perihal = db.Column(db.String(200), nullable=False)
    tujuan = db.Column(db.String(100), nullable=False)
    status = db.Column(db.String(50), nullable=False)
    file_bukti = db.Column(db.String(255), nullable=True)

class Agenda(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    judul = db.Column(db.String(150), nullable=False)
    tanggal = db.Column(db.String(20), nullable=False)
    waktu = db.Column(db.String(20), nullable=False)
    tempat = db.Column(db.String(100), nullable=False)
    kategori = db.Column(db.String(50), nullable=False)
    deskripsi = db.Column(db.Text, nullable=True)

class Sertifikat(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nomor = db.Column(db.String(50), nullable=False)
    nama_kegiatan = db.Column(db.String(150), nullable=False)
    nama_penerima = db.Column(db.String(100), nullable=False)
    tanggal = db.Column(db.String(20), nullable=False)
    jenis = db.Column(db.String(50), nullable=False)

class Proposal(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nomor = db.Column(db.String(50), nullable=False)
    judul = db.Column(db.String(150), nullable=False)
    penanggung_jawab = db.Column(db.String(100), nullable=False)
    anggaran = db.Column(db.Integer, nullable=False)
    tanggal_pengajuan = db.Column(db.String(20), nullable=False)
    status = db.Column(db.String(50), nullable=False)

class Anggota(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nama = db.Column(db.String(100), nullable=False)
    nim = db.Column(db.String(20), nullable=False)
    divisi = db.Column(db.String(50), nullable=False)
    angkatan = db.Column(db.Integer, nullable=False)
    status = db.Column(db.String(50), nullable=False)