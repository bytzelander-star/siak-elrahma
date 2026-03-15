import os
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from datetime import datetime, date
from models import db, Anggota, SuratMasuk, SuratKeluar, Agenda, Proposal, Sertifikat
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.secret_key = 'elrahma-siak-secret-2024'

basedir = os.path.abspath(os.path.dirname(__file__))


# Konfigurasi SQLite
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'siak_elrahma.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Inisialisasi database
db.init_app(app)

with app.app_context():
    db.create_all()

UPLOAD_FOLDER = os.path.join(basedir, 'static', 'uploads')
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER


os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/')
def dashboard():
    stats = {
        'surat_masuk': SuratMasuk.query.count(),
        'surat_keluar': SuratKeluar.query.count(),
        'agenda': Agenda.query.count(),
        'sertifikat': Sertifikat.query.count(),
        'proposal': Proposal.query.count(),
        'anggota': Anggota.query.count(),
    }
    
    today = date.today().isoformat()
    # Query upcoming agenda (tanggal >= hari ini) limit 3
    upcoming = Agenda.query.filter(Agenda.tanggal >= today).order_by(Agenda.tanggal.asc()).limit(3).all()
    # Query surat masuk terbaru limit 3
    recent_surat = SuratMasuk.query.order_by(SuratMasuk.tanggal.desc()).limit(3).all()
    
    return render_template('dashboard.html', stats=stats, upcoming=upcoming, recent_surat=recent_surat, active='dashboard')

# ── Surat Masuk ─────────────────────────────────────────────────────
@app.route('/surat/masuk')
def surat_masuk_page():
    surat_list = SuratMasuk.query.all()
    return render_template('surat_masuk.html', surat_list=surat_list, active='surat')

@app.route('/surat/masuk/tambah', methods=['GET','POST'])
def tambah_surat_masuk():
    if request.method == 'POST':
        file = request.files.get('file_bukti')
        nama_file_aman = None
        if file and file.filename != '':
            nama_file_aman = secure_filename(file.filename)
            # Simpan file fisik ke folder static/uploads
            file.save(os.path.join(app.config['UPLOAD_FOLDER'], nama_file_aman))
            
        surat_baru = SuratMasuk(
            nomor=request.form['nomor'],
            tanggal=request.form['tanggal'],
            perihal=request.form['perihal'],
            pengirim=request.form['pengirim'],
            status=request.form['status'],
            file_bukti=nama_file_aman
        )
        db.session.add(surat_baru)
        db.session.commit()
        flash('Surat masuk berhasil ditambahkan!', 'success')
        return redirect(url_for('surat_masuk_page'))
    return render_template('form_surat.html', mode='tambah', jenis='masuk', data=None, active='surat')

@app.route('/surat/masuk/edit/<int:id>', methods=['GET', 'POST'])
def edit_surat_masuk(id):
    # Ambil data surat berdasarkan ID, kalau tidak ada kembalikan 404
    surat = SuratMasuk.query.get_or_404(id)
    
    if request.method == 'POST':
        # Timpa data lama dengan data baru dari form
        surat.nomor = request.form['nomor']
        surat.tanggal = request.form['tanggal']
        surat.pengirim = request.form['pengirim']
        surat.perihal = request.form['perihal']
        surat.status = request.form['status']
        
        # Cek apakah ada file baru yang diupload
        file = request.files.get('file_bukti')
        if file and file.filename != '':
            from werkzeug.utils import secure_filename
            import os
            
            nama_file_aman = secure_filename(file.filename)
            file.save(os.path.join(app.config['UPLOAD_FOLDER'], nama_file_aman))
            surat.file_bukti = nama_file_aman # Update nama file di database
            # (Catatan: File lamanya masih ada di folder, untuk versi simpel kita biarkan saja)

        # Simpan perubahan ke database
        db.session.commit()
        flash('Surat masuk berhasil diperbarui!', 'success')
        return redirect(url_for('surat_masuk_page'))
        
    # Kirim parameter mode='edit' dan data=surat ke template
    return render_template('form_surat.html', mode='edit', jenis='masuk', data=surat, active='surat')


@app.route('/surat/masuk/hapus/<int:id>')
def hapus_surat_masuk(id):
    surat = SuratMasuk.query.get_or_404(id)
    db.session.delete(surat)
    db.session.commit()
    flash('Surat berhasil dihapus.', 'info')
    return redirect(url_for('surat_masuk_page'))

# ── Surat Keluar ────────────────────────────────────────────────────
@app.route('/surat/keluar')
def surat_keluar_page():
    surat_list = SuratKeluar.query.all()
    return render_template('surat_keluar.html', surat_list=surat_list, active='surat')

@app.route('/surat/keluar/tambah', methods=['GET','POST'])
def tambah_surat_keluar():
    if request.method == 'POST':
        file = request.files.get('file_bukti')
        nama_file_aman = None
        if file and file.filename != '':
            nama_file_aman = secure_filename(file.filename)
            # Simpan file fisik ke folder static/uploads
            file.save(os.path.join(app.config['UPLOAD_FOLDER'], nama_file_aman))
            
        surat_baru = SuratKeluar(
            nomor=request.form['nomor'],
            tanggal=request.form['tanggal'],
            perihal=request.form['perihal'],
            tujuan=request.form['tujuan'],
            status=request.form['status'],
            file_bukti=nama_file_aman
        )
        db.session.add(surat_baru)
        db.session.commit()
        flash('Surat keluar berhasil ditambahkan!', 'success')
        return redirect(url_for('surat_keluar_page'))
    return render_template('form_surat.html', mode='tambah', jenis='keluar', data=None, active='surat')

@app.route('/surat/keluar/edit/<int:id>', methods=['GET', 'POST'])
def edit_surat_keluar(id):
    # Ambil data surat berdasarkan ID, kalau tidak ada kembalikan 404
    surat = SuratKeluar.query.get_or_404(id)
    
    if request.method == 'POST':
        # Timpa data lama dengan data baru dari form
        surat.nomor = request.form['nomor']
        surat.tanggal = request.form['tanggal']
        surat.perihal = request.form['perihal']
        surat.tujuan = request.form['tujuan']
        surat.status = request.form['status'] # Ini nanti diambil dari dropdown
        
        # Cek apakah ada file baru yang diupload
        file = request.files.get('file_bukti')
        if file and file.filename != '':
            from werkzeug.utils import secure_filename
            import os
            
            nama_file_aman = secure_filename(file.filename)
            file.save(os.path.join(app.config['UPLOAD_FOLDER'], nama_file_aman))
            surat.file_bukti = nama_file_aman # Update nama file di database
            # (Catatan: File lamanya masih ada di folder, untuk versi simpel kita biarkan saja)

        # Simpan perubahan ke database
        db.session.commit()
        flash('Surat keluar berhasil diperbarui!', 'success')
        return redirect(url_for('surat_keluar_page'))
        
    # Kirim parameter mode='edit' dan data=surat ke template
    return render_template('form_surat.html', mode='edit', jenis='keluar', data=surat, active='surat')

@app.route('/surat/keluar/hapus/<int:id>')
def hapus_surat_keluar(id):
    surat = SuratKeluar.query.get_or_404(id)
    db.session.delete(surat)
    db.session.commit()
    flash('Surat berhasil dihapus.', 'info')
    return redirect(url_for('surat_keluar_page'))

# ── Agenda ──────────────────────────────────────────────────────────
@app.route('/agenda')
def agenda_page():
    today = date.today().isoformat()
    agenda_list = Agenda.query.order_by(Agenda.tanggal.asc()).all()
    return render_template('agenda.html', agenda_list=agenda_list, today=today, active='agenda')

@app.route('/agenda/tambah', methods=['GET','POST'])
def tambah_agenda():
    if request.method == 'POST':
        agenda_baru = Agenda(
            judul=request.form['judul'],
            tanggal=request.form['tanggal'],
            waktu=request.form['waktu'],
            tempat=request.form['tempat'],
            kategori=request.form['kategori'],
            deskripsi=request.form.get('deskripsi', '')
        )
        db.session.add(agenda_baru)
        db.session.commit()
        flash('Agenda berhasil ditambahkan!', 'success')
        return redirect(url_for('agenda_page'))
    return render_template('form_agenda.html', mode='tambah', data=None, active='agenda')

@app.route('/agenda/hapus/<int:id>')
def hapus_agenda(id):
    agenda = Agenda.query.get_or_404(id)
    db.session.delete(agenda)
    db.session.commit()
    flash('Agenda berhasil dihapus.', 'info')
    return redirect(url_for('agenda_page'))

# ── Sertifikat ──────────────────────────────────────────────────────
@app.route('/sertifikat')
def sertifikat_page():
    sertifikat_list = Sertifikat.query.all()
    return render_template('sertifikat.html', sertifikat_list=sertifikat_list, active='sertifikat')

@app.route('/sertifikat/tambah', methods=['GET','POST'])
def tambah_sertifikat():
    if request.method == 'POST':
        sertifikat_baru = Sertifikat(
            nomor=request.form['nomor'],
            nama_kegiatan=request.form['nama_kegiatan'],
            nama_penerima=request.form['nama_penerima'],
            tanggal=request.form['tanggal'],
            jenis=request.form['jenis']
        )
        db.session.add(sertifikat_baru)
        db.session.commit()
        flash('Data sertifikat berhasil ditambahkan!', 'success')
        return redirect(url_for('sertifikat_page'))
    
    # Auto-generate next number
    next_num = Sertifikat.query.count() + 1
    auto_nomor = f"SERT/{str(next_num).zfill(3)}/LDK-ER/2026" # Ubah ke 2026 karena ini tahun sekarang
    return render_template('form_sertifikat.html', mode='tambah', data=None, auto_nomor=auto_nomor, active='sertifikat')

@app.route('/sertifikat/hapus/<int:id>')
def hapus_sertifikat(id):
    sertifikat = Sertifikat.query.get_or_404(id)
    db.session.delete(sertifikat)
    db.session.commit()
    flash('Data sertifikat berhasil dihapus.', 'info')
    return redirect(url_for('sertifikat_page'))

# ── Proposal ────────────────────────────────────────────────────────
@app.route('/proposal')
def proposal_page():
    proposal_list = Proposal.query.all()
    return render_template('proposal.html', proposal_list=proposal_list, active='proposal')

@app.route('/proposal/tambah', methods=['GET','POST'])
def tambah_proposal():
    if request.method == 'POST':
        proposal_baru = Proposal(
            nomor=request.form['nomor'],
            judul=request.form['judul'],
            penanggung_jawab=request.form['penanggung_jawab'],
            anggaran=int(request.form.get('anggaran', 0)),
            tanggal_pengajuan=request.form['tanggal_pengajuan'],
            status=request.form['status']
        )
        db.session.add(proposal_baru)
        db.session.commit()
        flash('Proposal berhasil ditambahkan!', 'success')
        return redirect(url_for('proposal_page'))
    return render_template('form_proposal.html', mode='tambah', data=None, active='proposal')

@app.route('/proposal/hapus/<int:id>')
def hapus_proposal(id):
    proposal = Proposal.query.get_or_404(id)
    db.session.delete(proposal)
    db.session.commit()
    flash('Proposal berhasil dihapus.', 'info')
    return redirect(url_for('proposal_page'))

# ── Anggota ─────────────────────────────────────────────────────────
@app.route('/anggota')
def anggota_page():
    anggota_list = Anggota.query.all()
    return render_template('anggota.html', anggota_list=anggota_list, active='anggota')

@app.route('/anggota/tambah', methods=['GET','POST'])
def tambah_anggota():
    if request.method == 'POST':
        anggota_baru = Anggota(
            nama=request.form['nama'],
            nim=request.form['nim'],
            divisi=request.form['divisi'],
            angkatan=int(request.form['angkatan']),
            status=request.form['status']
        )
        db.session.add(anggota_baru)
        db.session.commit()
        flash('Data anggota berhasil ditambahkan!', 'success')
        return redirect(url_for('anggota_page'))
    return render_template('form_anggota.html', mode='tambah', data=None, active='anggota')

@app.route('/anggota/hapus/<int:id>')
def hapus_anggota(id):
    anggota = Anggota.query.get_or_404(id)
    db.session.delete(anggota)
    db.session.commit()
    flash('Data anggota berhasil dihapus.', 'info')
    return redirect(url_for('anggota_page'))

# ── API for calendar ────────────────────────────────────────────────
@app.route('/api/agenda')
def api_agenda():
    agendas = Agenda.query.all()
    events = []
    cat_colors = {
        'Kajian': '#D4A017',
        'Rapat': '#8B5E3C',
        'Event': '#C8860A',
        'Sosial': '#A0522D',
    }
    
    for a in agendas:
        events.append({
            'title': a.judul,
            'start': f"{a.tanggal}T{a.waktu}",
            'color': cat_colors.get(a.kategori, '#8B5E3C'),
            'extendedProps': {'tempat': a.tempat, 'kategori': a.kategori}
        })
    return jsonify(events)

@app.route('/agenda/edit/<int:id>', methods=['GET', 'POST'])
def edit_agenda(id):
    # Cari data agenda berdasarkan ID
    agenda = Agenda.query.get_or_404(id)
    
    if request.method == 'POST':
        # Update data dengan inputan baru dari form
        agenda.judul = request.form['judul']
        agenda.tanggal = request.form['tanggal']
        agenda.waktu = request.form['waktu']
        agenda.tempat = request.form['tempat']
        agenda.kategori = request.form['kategori']
        agenda.deskripsi = request.form.get('deskripsi', '')
        
        # Simpan perubahan
        db.session.commit()
        flash('Agenda berhasil diperbarui!', 'success')
        return redirect(url_for('agenda_page'))
        
    # Kirim parameter mode='edit' dan data agenda lama ke form
    return render_template('form_agenda.html', mode='edit', data=agenda, active='agenda')

if __name__ == '__main__':
    app.run(debug=True, port=5000)