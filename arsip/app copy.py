from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from datetime import datetime, date
import json

app = Flask(__name__)
app.secret_key = 'elrahma-siak-secret-2024'

# ── In-memory data stores ──────────────────────────────────────────
surat_masuk = [
    {"id": 1, "nomor": "SM/001/LDK-ER/I/2025", "tanggal": "2025-01-10", "perihal": "Undangan Seminar Dakwah Nasional", "pengirim": "FORKOM LDK Jawa Barat", "status": "Diproses"},
    {"id": 2, "nomor": "SM/002/LDK-ER/I/2025", "tanggal": "2025-01-15", "perihal": "Permohonan Kerja Sama Kegiatan", "pengirim": "BEM Fakultas Teknik", "status": "Selesai"},
    {"id": 3, "nomor": "SM/003/LDK-ER/I/2025", "tanggal": "2025-02-03", "perihal": "Undangan Musyawarah Besar LDK", "pengirim": "Pusat Kegiatan Mahasiswa", "status": "Menunggu"},
]

surat_keluar = [
    {"id": 1, "nomor": "SK/001/LDK-ER/I/2025", "tanggal": "2025-01-12", "perihal": "Permohonan Penggunaan Aula", "tujuan": "Biro Kemahasiswaan", "status": "Terkirim"},
    {"id": 2, "nomor": "SK/002/LDK-ER/I/2025", "tanggal": "2025-01-20", "perihal": "Undangan Kajian Rutin", "tujuan": "Seluruh Anggota LDK", "status": "Terkirim"},
    {"id": 3, "nomor": "SK/003/LDK-ER/II/2025", "tanggal": "2025-02-08", "perihal": "Proposal Kegiatan Tarhib Ramadhan", "tujuan": "Rektor Universitas", "status": "Draf"},
]

agenda_list = [
    {"id": 1, "judul": "Kajian Rutin Mingguan", "tanggal": "2025-03-17", "waktu": "16:00", "tempat": "Masjid Kampus", "kategori": "Kajian", "deskripsi": "Kajian kitab Riyadhus Shalihin bersama Ustadz Ahmad"},
    {"id": 2, "judul": "Rapat Koordinasi Pengurus", "tanggal": "2025-03-20", "waktu": "13:00", "tempat": "Sekretariat LDK", "kategori": "Rapat", "deskripsi": "Evaluasi program kerja bulan Maret"},
    {"id": 3, "judul": "Tarhib Ramadhan 1446H", "tanggal": "2025-03-25", "waktu": "08:00", "tempat": "Aula Gedung B", "kategori": "Event", "deskripsi": "Menyambut bulan suci Ramadhan dengan penuh semangat"},
    {"id": 4, "judul": "Pesantren Kilat Ramadhan", "tanggal": "2025-04-05", "waktu": "07:00", "tempat": "Masjid Kampus", "kategori": "Event", "deskripsi": "Program intensif selama 3 hari di bulan Ramadhan"},
    {"id": 5, "judul": "Buka Puasa Bersama", "tanggal": "2025-04-10", "waktu": "17:00", "tempat": "Taman Kampus", "kategori": "Sosial", "deskripsi": "Buka puasa bersama seluruh civitas akademika"},
]

sertifikat_list = [
    {"id": 1, "nomor": "SERT/001/LDK-ER/2025", "nama_kegiatan": "Seminar Kebangsaan dan Keislaman", "nama_penerima": "Ahmad Fauzan", "tanggal": "2025-01-25", "jenis": "Peserta"},
    {"id": 2, "nomor": "SERT/002/LDK-ER/2025", "nama_kegiatan": "Seminar Kebangsaan dan Keislaman", "nama_penerima": "Siti Aisyah", "tanggal": "2025-01-25", "jenis": "Peserta"},
    {"id": 3, "nomor": "SERT/003/LDK-ER/2025", "nama_kegiatan": "Pelatihan Kader Dakwah", "nama_penerima": "Muhammad Rizky", "tanggal": "2025-02-14", "jenis": "Panitia"},
    {"id": 4, "nomor": "SERT/004/LDK-ER/2025", "nama_kegiatan": "Pelatihan Kader Dakwah", "nama_penerima": "Nur Hidayah", "tanggal": "2025-02-14", "jenis": "Peserta"},
]

proposal_list = [
    {"id": 1, "nomor": "PROP/001/LDK-ER/I/2025", "judul": "Seminar Nasional Moderasi Beragama", "penanggung_jawab": "Div. Syiar", "anggaran": 12500000, "tanggal_pengajuan": "2025-01-08", "status": "Disetujui"},
    {"id": 2, "nomor": "PROP/002/LDK-ER/I/2025", "judul": "Pelatihan Kader Dakwah Angkatan XIV", "penanggung_jawab": "Div. Kaderisasi", "anggaran": 8750000, "tanggal_pengajuan": "2025-01-20", "status": "Disetujui"},
    {"id": 3, "nomor": "PROP/003/LDK-ER/II/2025", "judul": "Tarhib Ramadhan 1446H", "penanggung_jawab": "Div. Syiar", "anggaran": 15000000, "tanggal_pengajuan": "2025-02-10", "status": "Proses Review"},
    {"id": 4, "nomor": "PROP/004/LDK-ER/II/2025", "judul": "Bakti Sosial Ramadhan", "penanggung_jawab": "Div. Sosial", "anggaran": 6500000, "tanggal_pengajuan": "2025-02-18", "status": "Draf"},
]

anggota_list = [
    {"id": 1, "nama": "Abdullah Faqih", "nim": "2021001234", "divisi": "Ketua Umum", "angkatan": 2021, "status": "Aktif"},
    {"id": 2, "nama": "Fatimah Az-Zahra", "nim": "2021005678", "divisi": "Sekretaris", "angkatan": 2021, "status": "Aktif"},
    {"id": 3, "nama": "Umar Syahputra", "nim": "2022002345", "divisi": "Div. Syiar", "angkatan": 2022, "status": "Aktif"},
    {"id": 4, "nama": "Khadijah Salsabila", "nim": "2022007890", "divisi": "Div. Kaderisasi", "angkatan": 2022, "status": "Aktif"},
    {"id": 5, "nama": "Hasan Al-Bashri", "nim": "2023003456", "divisi": "Div. Sosial", "angkatan": 2023, "status": "Aktif"},
    {"id": 6, "nama": "Zainab Maulida", "nim": "2023008901", "divisi": "Div. Media", "angkatan": 2023, "status": "Aktif"},
]

# ── Routes ──────────────────────────────────────────────────────────

@app.route('/')
def dashboard():
    stats = {
        'surat_masuk': len(surat_masuk),
        'surat_keluar': len(surat_keluar),
        'agenda': len(agenda_list),
        'sertifikat': len(sertifikat_list),
        'proposal': len(proposal_list),
        'anggota': len(anggota_list),
    }
    # Upcoming agenda (sorted)
    today = date.today().isoformat()
    upcoming = sorted([a for a in agenda_list if a['tanggal'] >= today], key=lambda x: x['tanggal'])[:3]
    recent_surat = sorted(surat_masuk, key=lambda x: x['tanggal'], reverse=True)[:3]
    return render_template('dashboard.html', stats=stats, upcoming=upcoming, recent_surat=recent_surat, active='dashboard')

# ── Surat Masuk ─────────────────────────────────────────────────────
@app.route('/surat/masuk')
def surat_masuk_page():
    return render_template('surat_masuk.html', surat_list=surat_masuk, active='surat')

@app.route('/surat/masuk/tambah', methods=['GET','POST'])
def tambah_surat_masuk():
    if request.method == 'POST':
        new_id = max([s['id'] for s in surat_masuk], default=0) + 1
        surat_masuk.append({
            "id": new_id,
            "nomor": request.form['nomor'],
            "tanggal": request.form['tanggal'],
            "perihal": request.form['perihal'],
            "pengirim": request.form['pengirim'],
            "status": request.form['status'],
        })
        flash('Surat masuk berhasil ditambahkan!', 'success')
        return redirect(url_for('surat_masuk_page'))
    return render_template('form_surat.html', mode='tambah', jenis='masuk', data=None, active='surat')

@app.route('/surat/masuk/hapus/<int:id>')
def hapus_surat_masuk(id):
    global surat_masuk
    surat_masuk = [s for s in surat_masuk if s['id'] != id]
    flash('Surat berhasil dihapus.', 'info')
    return redirect(url_for('surat_masuk_page'))

# ── Surat Keluar ────────────────────────────────────────────────────
@app.route('/surat/keluar')
def surat_keluar_page():
    return render_template('surat_keluar.html', surat_list=surat_keluar, active='surat')

@app.route('/surat/keluar/tambah', methods=['GET','POST'])
def tambah_surat_keluar():
    if request.method == 'POST':
        new_id = max([s['id'] for s in surat_keluar], default=0) + 1
        surat_keluar.append({
            "id": new_id,
            "nomor": request.form['nomor'],
            "tanggal": request.form['tanggal'],
            "perihal": request.form['perihal'],
            "tujuan": request.form['tujuan'],
            "status": request.form['status'],
        })
        flash('Surat keluar berhasil ditambahkan!', 'success')
        return redirect(url_for('surat_keluar_page'))
    return render_template('form_surat.html', mode='tambah', jenis='keluar', data=None, active='surat')

@app.route('/surat/keluar/hapus/<int:id>')
def hapus_surat_keluar(id):
    global surat_keluar
    surat_keluar = [s for s in surat_keluar if s['id'] != id]
    flash('Surat berhasil dihapus.', 'info')
    return redirect(url_for('surat_keluar_page'))

# ── Agenda ──────────────────────────────────────────────────────────
@app.route('/agenda')
def agenda_page():
    today = date.today().isoformat()
    sorted_agenda = sorted(agenda_list, key=lambda x: x['tanggal'])
    return render_template('agenda.html', agenda_list=sorted_agenda, today=today, active='agenda')

@app.route('/agenda/tambah', methods=['GET','POST'])
def tambah_agenda():
    if request.method == 'POST':
        new_id = max([a['id'] for a in agenda_list], default=0) + 1
        agenda_list.append({
            "id": new_id,
            "judul": request.form['judul'],
            "tanggal": request.form['tanggal'],
            "waktu": request.form['waktu'],
            "tempat": request.form['tempat'],
            "kategori": request.form['kategori'],
            "deskripsi": request.form.get('deskripsi', ''),
        })
        flash('Agenda berhasil ditambahkan!', 'success')
        return redirect(url_for('agenda_page'))
    return render_template('form_agenda.html', mode='tambah', data=None, active='agenda')

@app.route('/agenda/hapus/<int:id>')
def hapus_agenda(id):
    global agenda_list
    agenda_list = [a for a in agenda_list if a['id'] != id]
    flash('Agenda berhasil dihapus.', 'info')
    return redirect(url_for('agenda_page'))

# ── Sertifikat ──────────────────────────────────────────────────────
@app.route('/sertifikat')
def sertifikat_page():
    return render_template('sertifikat.html', sertifikat_list=sertifikat_list, active='sertifikat')

@app.route('/sertifikat/tambah', methods=['GET','POST'])
def tambah_sertifikat():
    if request.method == 'POST':
        new_id = max([s['id'] for s in sertifikat_list], default=0) + 1
        sertifikat_list.append({
            "id": new_id,
            "nomor": request.form['nomor'],
            "nama_kegiatan": request.form['nama_kegiatan'],
            "nama_penerima": request.form['nama_penerima'],
            "tanggal": request.form['tanggal'],
            "jenis": request.form['jenis'],
        })
        flash('Data sertifikat berhasil ditambahkan!', 'success')
        return redirect(url_for('sertifikat_page'))
    # Auto-generate next number
    next_num = len(sertifikat_list) + 1
    auto_nomor = f"SERT/{str(next_num).zfill(3)}/LDK-ER/2025"
    return render_template('form_sertifikat.html', mode='tambah', data=None, auto_nomor=auto_nomor, active='sertifikat')

@app.route('/sertifikat/hapus/<int:id>')
def hapus_sertifikat(id):
    global sertifikat_list
    sertifikat_list = [s for s in sertifikat_list if s['id'] != id]
    flash('Data sertifikat berhasil dihapus.', 'info')
    return redirect(url_for('sertifikat_page'))

# ── Proposal ────────────────────────────────────────────────────────
@app.route('/proposal')
def proposal_page():
    return render_template('proposal.html', proposal_list=proposal_list, active='proposal')

@app.route('/proposal/tambah', methods=['GET','POST'])
def tambah_proposal():
    if request.method == 'POST':
        new_id = max([p['id'] for p in proposal_list], default=0) + 1
        proposal_list.append({
            "id": new_id,
            "nomor": request.form['nomor'],
            "judul": request.form['judul'],
            "penanggung_jawab": request.form['penanggung_jawab'],
            "anggaran": int(request.form.get('anggaran', 0)),
            "tanggal_pengajuan": request.form['tanggal_pengajuan'],
            "status": request.form['status'],
        })
        flash('Proposal berhasil ditambahkan!', 'success')
        return redirect(url_for('proposal_page'))
    return render_template('form_proposal.html', mode='tambah', data=None, active='proposal')

@app.route('/proposal/hapus/<int:id>')
def hapus_proposal(id):
    global proposal_list
    proposal_list = [p for p in proposal_list if p['id'] != id]
    flash('Proposal berhasil dihapus.', 'info')
    return redirect(url_for('proposal_page'))

# ── Anggota ─────────────────────────────────────────────────────────
@app.route('/anggota')
def anggota_page():
    return render_template('anggota.html', anggota_list=anggota_list, active='anggota')

@app.route('/anggota/tambah', methods=['GET','POST'])
def tambah_anggota():
    if request.method == 'POST':
        new_id = max([a['id'] for a in anggota_list], default=0) + 1
        anggota_list.append({
            "id": new_id,
            "nama": request.form['nama'],
            "nim": request.form['nim'],
            "divisi": request.form['divisi'],
            "angkatan": int(request.form['angkatan']),
            "status": request.form['status'],
        })
        flash('Data anggota berhasil ditambahkan!', 'success')
        return redirect(url_for('anggota_page'))
    return render_template('form_anggota.html', mode='tambah', data=None, active='anggota')

@app.route('/anggota/hapus/<int:id>')
def hapus_anggota(id):
    global anggota_list
    anggota_list = [a for a in anggota_list if a['id'] != id]
    flash('Data anggota berhasil dihapus.', 'info')
    return redirect(url_for('anggota_page'))

# ── API for calendar ────────────────────────────────────────────────
@app.route('/api/agenda')
def api_agenda():
    events = []
    for a in agenda_list:
        cat_colors = {
            'Kajian': '#D4A017',
            'Rapat': '#8B5E3C',
            'Event': '#C8860A',
            'Sosial': '#A0522D',
        }
        events.append({
            'title': a['judul'],
            'start': a['tanggal'] + 'T' + a['waktu'],
            'color': cat_colors.get(a['kategori'], '#8B5E3C'),
            'extendedProps': {'tempat': a['tempat'], 'kategori': a['kategori']}
        })
    return jsonify(events)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
