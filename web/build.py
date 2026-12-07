# -*- coding: utf-8 -*-
"""Generator website SMK Tamansiswa Mojokerto. Jalankan: python3 build.py
Semua konten ada di bagian DATA. Ubah di sini lalu jalankan ulang untuk menghasilkan HTML."""
import os, json, html as H

OUT = os.path.dirname(os.path.abspath(__file__))
OFF = 'https://smktamansiswamjk.sch.id/'
S = dict(name='SMK Tamansiswa Mojokerto', motto='Religius, Disiplin, Tertib, Bahagia', phone='0321-321206', tel='0321321206',
         wa='081330609207', wa_intl='6281330609207', email='cs@smktamansiswamjk.sch.id',
         addr='Jl. Panderman VIII, Kel. Wates, Kec. Magersari, Kota Mojokerto, Jawa Timur',
         yt='https://youtube.com/@smktamansiswamojokerto4021')
SOC = [('f', 'Facebook', 'https://www.facebook.com/smktamansiswamjk'), ('X', 'X (Twitter)', 'https://twitter.com/tamansiswamjk'),
       ('ig', 'Instagram', 'https://www.instagram.com/smktamansiswamjk'), ('yt', 'YouTube', S['yt']),
       ('tt', 'TikTok', 'https://www.tiktok.com/@smktamansiswamjk'), ('@', 'Email', 'mailto:' + S['email'])]
IMG = 'https://smktamansiswamjk.sch.id/wp-content/uploads/'
KS_FOTO = 'https://smktamansiswamjk.sch.id/wp-content/uploads/2024/01/P-WILLY-e1705771613648.png'
KS = 'Ki Willibrordus Widya Christanto, S.E., M.M.'

# ---------------------------------------------------------------- DATA
NEWS = [
    dict(slug='berita-pra-mpls-2026', t='PRA MPLS 2026/2027', d='Senin, 6 Juli 2026', cat='Kegiatan', img=IMG + '2026/07/MPLS-2026-1-600x450.jpeg', off=OFF + '?p=741',
         sum='Informasi untuk murid baru Tahun Ajaran 2026/2027 sebelum Masa Pengenalan Lingkungan Sekolah (MPLS).',
         body=['Sekolah mengundang murid baru Tahun Ajaran 2026/2027 untuk hadir pada **Sabtu, 11 Juli 2026 pukul 07.30 WIB**. Kehadiran ini untuk pembagian gugus MPLS.',
               'Peserta didik diminta memakai **seragam olahraga SMP/MTs asal**. Pertanyaan lain dapat disampaikan lewat WhatsApp panitia di ' + S['wa'] + '.']),
    dict(slug='berita-hari-santri-2025', t='Memperingati Hari Santri Nasional 2025', d='Rabu, 22 Oktober 2025', cat='Kegiatan', img=IMG + '2025/10/SPMB-20262027-600x450.jpg', off=OFF + '?p=734',
         sum='Keluarga besar SMK Tamansiswa Mojokerto memperingati Hari Santri Nasional pada 22 Oktober 2025.',
         body=['Hari Santri Nasional diperingati setiap 22 Oktober. Pada 2025, SMK Tamansiswa Mojokerto ikut memperingatinya sebagai bagian dari pembiasaan nilai religius di sekolah.']),
    dict(slug='berita-peresmian-tefa', t='Peresmian TEFA SMK Tamansiswa Mojokerto Bekerjasama dengan Bengkel Resmi Suzuki Mojokerto', d='Rabu, 22 Oktober 2025', cat='TEFA', img=IMG + '2025/10/OPENING-TEFA-2025-600x450.jpg', off=OFF + '?p=729',
         sum='Teaching Factory (TEFA) diresmikan bersama bengkel resmi Suzuki Mojokerto.',
         body=['SMK Tamansiswa Mojokerto meresmikan Teaching Factory (TEFA) yang bekerja sama dengan bengkel resmi Suzuki Mojokerto.',
               'TEFA adalah model pembelajaran yang membawa suasana kerja industri ke sekolah, sehingga siswa berlatih dengan standar dan alur kerja yang mendekati dunia usaha dan dunia industri.']),
    dict(slug='berita-dance-skata-juara-1', t='Tim Dance Skata mendapat Juara 1 Kompetisi Dance FORMASDA CUP Se Jatim 2025', d='Senin, 13 Oktober 2025', cat='Prestasi', img=IMG + '2025/10/DANCE-JUARA-1-12-Oktober-2025.zip-1-600x450.jpeg', off=OFF + '?p=719',
         sum='Tim Dance Skata meraih Juara 1 pada kompetisi dance FORMASDA CUP tingkat Jawa Timur 2025.',
         body=['Tim Dance Skata SMK Tamansiswa Mojokerto meraih **Juara 1** pada Kompetisi Dance FORMASDA CUP se-Jawa Timur 2025.',
               'Prestasi ini menambah catatan bakat siswa di bidang seni dan olahraga di luar kegiatan kejuruan.']),
]
ANN = [
    dict(t='Info untuk murid baru: PRA MPLS 2026/2027', d='6 Juli 2026', body='Murid baru diminta hadir **Sabtu, 11 Juli 2026 pukul 07.30 WIB** untuk pembagian gugus MPLS, dengan seragam olahraga SMP/MTs asal.'),
    dict(t='SPMB 2026/2027 Gelombang Inden', d='Info SPMB', body='SPMB SMK Tamansiswa Mojokerto Tahun Ajaran 2026/2027 membuka **Gelombang Inden**. Calon peserta didik mendapat **potongan daftar ulang sebesar Rp 400.000**. Kuota terbatas, segera hubungi panitia di WhatsApp ' + S['wa'] + '.'),
    dict(t='Bursa Kerja Khusus (BKK) siap mengantar lulusan', d='Info BKK', body='Bursa Kerja Khusus (BKK) siap menyalurkan lulusan ke dunia usaha dan dunia industri.'),
]
PROG = [
    dict(slug='program-titl', code='TITL', t='Teknik Instalasi Tenaga Listrik', off=OFF + '?p=52', offname='Teknik Ketenagalistrikan',
         lead='Program keahlian untuk siswa yang tertarik pada kelistrikan, dari instalasi rumah dan gedung sampai pemanfaatan energi listrik.',
         learn=['Dasar kelistrikan dan pengukuran listrik', 'Instalasi penerangan dan tenaga listrik', 'Gambar teknik listrik dan pembacaan diagram', 'Pemeliharaan peralatan listrik dan keselamatan kerja (K3)'],
         career=['Teknisi instalasi listrik', 'Teknisi pemeliharaan listrik industri', 'Wirausaha jasa instalasi listrik', 'Melanjutkan ke pendidikan tinggi teknik elektro']),
    dict(slug='program-tpm', code='TPM', t='Teknik Pemesinan', off=OFF + '?p=73', offname='Teknik Mesin',
         lead='Program keahlian untuk siswa yang suka membuat dan membentuk komponen logam menggunakan mesin perkakas.',
         learn=['Gambar teknik dan pembacaan toleransi', 'Pengoperasian mesin bubut dan mesin frais', 'Pengukuran presisi dan kontrol kualitas', 'Keselamatan kerja di bengkel pemesinan'],
         career=['Operator mesin perkakas', 'Teknisi pemeliharaan mesin', 'Wirausaha bengkel bubut', 'Melanjutkan ke pendidikan tinggi teknik mesin']),
    dict(slug='program-tkr', code='TKR', t='Teknik Kendaraan Ringan', off=OFF + '?p=77', offname='Teknik Otomotif',
         lead='Program keahlian untuk siswa yang ingin menguasai perawatan dan perbaikan kendaraan ringan. Praktiknya didukung TEFA bersama bengkel resmi Suzuki Mojokerto.',
         learn=['Dasar mesin dan sistem kendaraan ringan', 'Perawatan berkala dan servis kendaraan', 'Sistem kelistrikan dan kelistrikan bodi otomotif', 'Keselamatan kerja dan alur kerja bengkel'],
         career=['Mekanik kendaraan ringan', 'Teknisi servis di bengkel resmi', 'Wirausaha bengkel', 'Melanjutkan ke pendidikan tinggi teknik otomotif']),
    dict(slug='program-tjkt', code='TJKT', t='Teknik Jaringan Komputer dan Telekomunikasi', off=OFF + '?p=82', offname='Teknik Komputer & Jaringan',
         lead='Program keahlian untuk siswa yang tertarik pada komputer, jaringan, dan perangkat telekomunikasi.',
         learn=['Perakitan dan perawatan komputer', 'Konfigurasi jaringan lokal dan internet', 'Administrasi sistem dan server dasar', 'Keamanan jaringan dan dasar telekomunikasi'],
         career=['Teknisi jaringan komputer', 'Administrator jaringan', 'Teknisi helpdesk dan IT support', 'Melanjutkan ke pendidikan tinggi teknologi informasi']),
]
CATS = lambda n: OFF + '?cat=' + str(n)

# Halaman konten. blok: ('p',teks) ('ul',[..]) ('h',judul) ('kv',[(k,v)]) ('steps',[(judul,teks)]) ('faq',[(q,a)]) ('tl',[(tgl,judul,teks)]) ('cards',[(judul,teks,href)])
# ('cta',teks,label,href) ('note',teks) ('map',) ('org',) ('ann',) ('officialcat',label,url) ('form_kontak',) ('form_spmb',)
PAGES = {}
def page(slug, title, group, lead, blocks): PAGES[slug] = dict(t=title, g=group, lead=lead, b=blocks)

page('sambutan', 'Sambutan Kepala Sekolah', 'Profil', 'Salam dan Bahagia dari keluarga besar SMK Tamansiswa Mojokerto.', [
    ('kepsek',),
    ('p', 'Salam dan Bahagia. Selamat datang di website resmi SMK Tamansiswa Mojokerto. Kami berharap website ini membantu calon peserta didik, orang tua, alumni, dan mitra industri mengenal sekolah kami dengan lebih mudah.'),
    ('p', 'Sekolah kami memegang empat nilai: **religius, disiplin, tertib, dan bahagia**. Nilai ini kami jalankan dalam pembelajaran sehari-hari, di kelas maupun di bengkel dan laboratorium, supaya lulusan siap bekerja, siap berwirausaha, atau siap melanjutkan pendidikan.'),
    ('p', 'Kami juga membuka pintu selebar mungkin bagi dunia usaha dan dunia industri melalui Bursa Kerja Khusus dan Teaching Factory. Mari bergabung bersama keluarga besar Tamansiswa.'),
    ('note', 'Teks sambutan ini disusun dari nilai dan moto sekolah. Naskah resmi dapat dibaca di <a href="' + OFF + '?p=87" target="_blank" rel="noopener">halaman sambutan situs resmi</a>.')])
page('visi-misi', 'Visi dan Misi', 'Profil', 'Arah dan komitmen SMK Tamansiswa Mojokerto: Religius, Disiplin, Tertib, Bahagia.', [
    ('h', 'Visi'),
    ('p', 'Menjadi SMK yang menghasilkan lulusan **religius, disiplin, tertib, dan bahagia**, kompeten di bidangnya, serta siap bekerja di dunia usaha dan dunia industri.'),
    ('h', 'Misi'),
    ('ul', ['Menanamkan nilai religius dan akhlak mulia dalam kehidupan sekolah.', 'Membiasakan disiplin dan tata tertib di lingkungan sekolah.',
            'Menyelenggarakan pembelajaran kejuruan yang selaras dengan kebutuhan dunia usaha dan dunia industri, melalui praktik, Teaching Factory, dan Bursa Kerja Khusus.',
            'Menciptakan suasana belajar yang ramah dan bahagia, sesuai semangat "Salam dan Bahagia".',
            'Mengembangkan minat dan bakat siswa melalui ekstrakurikuler, olahraga, dan seni.']),
    ('h', 'Moto'), ('p', '**Religius, Disiplin, Tertib, Bahagia**'),
    ('note', 'Rumusan visi dan misi di atas disusun berdasarkan moto sekolah. Rumusan resmi tersedia di <a href="' + OFF + '?p=126" target="_blank" rel="noopener">halaman Visi dan Misi situs resmi</a>.')])
page('struktur-organisasi', 'Struktur Organisasi', 'Profil', 'Susunan tugas dan tanggung jawab di SMK Tamansiswa Mojokerto.', [
    ('org',), ('officialcat', 'Lihat bagan resmi di situs sekolah', OFF + '?p=702')])
page('data-sekolah', 'Data Sekolah', 'Profil', 'Identitas resmi SMK Tamansiswa Mojokerto menurut data Kemendikdasmen.', [
    ('kv', [('Nama sekolah', 'SMKS Tamansiswa Mojokerto'), ('NPSN', '20534784'), ('Status', 'Swasta'), ('Bentuk pendidikan', 'SMK (jenjang menengah)'),
            ('Alamat', 'Jl. Panderman VIII, Kel. Wates, Kec. Magersari, Kota Mojokerto, Prov. Jawa Timur'),
            ('Naungan', 'Yayasan Persatuan Perguruan Tamansiswa Cabang Mojokerto'), ('NPYP', 'AN2387'), ('No. SK pendirian', '2529/32.4/1997'),
            ('Telepon', S['phone']), ('Email', S['email'])]),
    ('note', 'Sumber: <a href="https://referensi.data.kemendikdasmen.go.id/pendidikan/npsn/20534784" target="_blank" rel="noopener">Referensi Data Kemendikdasmen</a>.')])
page('peta-lokasi', 'Peta Lokasi', 'Profil', 'Temukan SMK Tamansiswa Mojokerto di Jl. Panderman VIII, Wates, Magersari, Kota Mojokerto.', [
    ('map',), ('kv', [('Alamat', S['addr']), ('Telepon', S['phone']), ('WhatsApp', S['wa'])]),
    ('cta', 'Butuh petunjuk arah dari lokasimu?', 'Buka di Google Maps', 'https://www.google.com/maps?q=-7.4583,112.4528')])

for p in PROG:
    page(p['slug'], p['t'] + ' (' + p['code'] + ')', 'Program Keahlian', p['lead'], [
        ('h', 'Apa yang dipelajari'), ('ul', p['learn']), ('h', 'Prospek setelah lulus'), ('ul', p['career']),
        ('note', 'Di situs resmi sekolah, program ini ditulis sebagai "' + p['offname'] + '". Uraian di atas bersifat umum untuk bidang keahliannya. Penjelasan resmi ada di <a href="' + p['off'] + '" target="_blank" rel="noopener">halaman program</a>.'),
        ('cta', 'Tertarik masuk jurusan ini?', 'Daftar SPMB 2026', 'spmb.html')])

page('spmb', 'Informasi SPMB 2026/2027', 'SPMB 2026', 'Sistem Penerimaan Murid Baru SMK Tamansiswa Mojokerto Tahun Ajaran 2026/2027.', [
    ('p', 'SPMB SMK Tamansiswa Mojokerto Tahun Ajaran 2026/2027 membuka **Gelombang Inden**. Calon peserta didik mendapat **potongan daftar ulang sebesar Rp 400.000**. Kuota terbatas, jadi jangan sampai kehabisan.'),
    ('h', 'Paket keahlian yang dibuka'), ('cards', [(p['t'] + ' (' + p['code'] + ')', p['lead'], p['slug'] + '.html') for p in PROG]),
    ('h', 'Mengapa memilih SMK Tamansiswa Mojokerto'), ('ul', ['Bursa Kerja Khusus (BKK) siap mengantar lulusan ke dunia usaha dan dunia industri.', 'Teaching Factory (TEFA) bersama bengkel resmi Suzuki Mojokerto.', 'Lingkungan belajar yang religius, disiplin, tertib, dan bahagia.', 'Beragam ekstrakurikuler: E-Sport, Al Banjari, dance, dan olahraga.']),
    ('cta', 'Ada pertanyaan seputar pendaftaran?', 'Hubungi panitia lewat WhatsApp', 'spmb-daftar.html'),
    ('note', 'Jadwal gelombang dan rincian biaya terbaru diumumkan panitia. Tanyakan langsung ke WhatsApp ' + S['wa'] + ' atau lihat <a href="' + OFF + '?p=295" target="_blank" rel="noopener">halaman SPMB resmi</a>.')])
page('spmb-alur', 'Alur Pendaftaran', 'SPMB 2026', 'Langkah umum mendaftar sebagai murid baru.', [
    ('steps', [('Cari informasi', 'Baca halaman SPMB dan pilih paket keahlian yang diminati.'), ('Hubungi panitia', 'Sampaikan niat mendaftar lewat WhatsApp ' + S['wa'] + ' atau formulir pendaftaran awal di website ini.'),
               ('Lengkapi berkas', 'Siapkan berkas yang diminta panitia, misalnya fotokopi ijazah atau surat keterangan lulus, kartu keluarga, dan pas foto.'), ('Daftar ulang', 'Selesaikan daftar ulang sesuai arahan panitia. Gelombang Inden mendapat potongan Rp 400.000.'),
               ('Ikuti MPLS', 'Hadir pada kegiatan pengenalan lingkungan sekolah sesuai jadwal yang diumumkan.')]),
    ('note', 'Urutan di atas adalah panduan umum. Syarat dan jadwal pastinya mengikuti pengumuman panitia SPMB.')])
page('spmb-faq', 'Pertanyaan Umum SPMB', 'SPMB 2026', 'Jawaban singkat untuk pertanyaan yang sering diajukan calon murid dan orang tua.', [
    ('faq', [('Jurusan apa saja yang tersedia?', 'Teknik Instalasi Tenaga Listrik (TITL), Teknik Pemesinan (TPM), Teknik Kendaraan Ringan (TKR), dan Teknik Jaringan Komputer dan Telekomunikasi (TJKT).'),
             ('Apa itu Gelombang Inden?', 'Gelombang pendaftaran awal. Peserta yang mendaftar pada gelombang ini mendapat potongan daftar ulang Rp 400.000.'),
             ('Bagaimana cara bertanya ke panitia?', 'Lewat WhatsApp ' + S['wa'] + ', telepon ' + S['phone'] + ', atau email ' + S['email'] + '.'),
             ('Apakah lulusan dibantu mencari kerja?', 'Ya. Bursa Kerja Khusus (BKK) sekolah siap mengantar lulusan ke dunia usaha dan dunia industri.'),
             ('Di mana lokasi sekolah?', S['addr'] + '. Lihat menu Profil, Peta Lokasi.')])])
page('spmb-daftar', 'Hubungi Panitia SPMB', 'SPMB 2026', 'Isi formulir ini, lalu kirim lewat WhatsApp ke panitia SPMB.', [('form_spmb',)])

page('berita', 'Berita Terbaru', 'Media', 'Kabar dan kegiatan terbaru SMK Tamansiswa Mojokerto.', [('news_list',)])
page('pengumuman', 'Pengumuman', 'Media', 'Pengumuman penting untuk calon murid, siswa, dan orang tua.', [('ann',)])
page('agenda', 'Agenda dan Jejak Kegiatan', 'Media', 'Kegiatan sekolah yang tercatat di situs resmi.', [
    ('tl', [('6 – 11 Juli 2026', 'PRA MPLS 2026/2027', 'Murid baru hadir Sabtu, 11 Juli 2026 pukul 07.30 WIB untuk pembagian gugus MPLS.'),
            ('22 Oktober 2025', 'Peresmian TEFA bersama bengkel resmi Suzuki Mojokerto', 'Teaching Factory diresmikan sebagai wadah praktik siswa berstandar industri.'),
            ('22 Oktober 2025', 'Peringatan Hari Santri Nasional 2025', 'Keluarga besar sekolah memperingati Hari Santri Nasional.'),
            ('12 – 13 Oktober 2025', 'Tim Dance Skata Juara 1 FORMASDA CUP se-Jatim', 'Prestasi tingkat Jawa Timur di bidang dance.')]),
    ('note', 'Agenda mendatang diumumkan lewat halaman Pengumuman dan media sosial sekolah.')])
page('buletin-adiwiyata', 'Buletin Adiwiyata', 'Media', 'Kegiatan peduli lingkungan dan budaya hidup bersih di sekolah.', [
    ('p', 'Adiwiyata adalah program sekolah peduli dan berbudaya lingkungan. Buletin Adiwiyata SMK Tamansiswa Mojokerto memuat kabar kegiatan kebersihan, penghijauan, dan pengelolaan lingkungan sekolah.'),
    ('officialcat', 'Baca arsip Buletin Adiwiyata', CATS(27))])

page('osis', 'OSIS dan PPTS', 'Kesiswaan', 'Wadah kepemimpinan dan kegiatan siswa.', [
    ('p', 'Organisasi siswa (OSIS/PPTS) melatih tanggung jawab, kerja sama, dan kepemimpinan melalui kegiatan sekolah seperti peringatan hari besar dan lomba antarkelas.'),
    ('officialcat', 'Lihat kegiatan PPTS/OSIS di situs resmi', CATS(28))])
page('ekstrakurikuler', 'Ekstrakurikuler', 'Kesiswaan', 'Menyalurkan minat dan bakat di luar jam pelajaran.', [
    ('cards', [('E-Sport', 'Kompetisi dan latihan game kompetitif.', 'esport.html'), ('Al Banjari', 'Seni musik hadrah islami.', 'al-banjari.html'), ('Dance', 'Tim Dance Skata, Juara 1 FORMASDA CUP se-Jatim 2025.', 'berita-dance-skata-juara-1.html'),
               ('Tamansiswa Sport Competition', 'Kompetisi olahraga sekolah.', 'tsc.html')])])
page('esport', 'E-Sport', 'Kesiswaan', 'Ekstrakurikuler game kompetitif.', [('p', 'Ekstrakurikuler E-Sport memberi ruang bagi siswa yang gemar game kompetitif untuk berlatih dalam tim, mengasah strategi, dan mengikuti kompetisi dengan sportif.'), ('officialcat', 'Lihat kabar E-Sport di situs resmi', CATS(29))])
page('al-banjari', 'Al Banjari', 'Kesiswaan', 'Seni musik hadrah islami.', [('p', 'Al Banjari adalah kesenian rebana dan shalawat. Kegiatan ini sejalan dengan nilai religius sekolah dan tampil pada berbagai peringatan keagamaan.'), ('officialcat', 'Lihat kabar Al Banjari di situs resmi', CATS(44))])
page('tsc', 'Tamansiswa Sport Competition', 'Kesiswaan', 'Kompetisi olahraga di lingkungan sekolah.', [('p', 'Tamansiswa Sport Competition (TSC) adalah ajang olahraga yang menumbuhkan sportivitas, kebugaran, dan kebersamaan antarsiswa.'), ('officialcat', 'Lihat kabar TSC di situs resmi', CATS(34))])
page('prestasi', 'Prestasi Siswa', 'Kesiswaan', 'Capaian siswa SMK Tamansiswa Mojokerto.', [
    ('cards', [(NEWS[3]['t'], NEWS[3]['d'], NEWS[3]['slug'] + '.html')]), ('officialcat', 'Lihat semua prestasi di situs resmi', CATS(22))])

page('tefa', 'Teaching Factory (TEFA)', 'Humas & BKK', 'Pembelajaran berstandar industri bersama mitra.', [
    ('p', 'Teaching Factory (TEFA) membawa suasana kerja industri ke sekolah. Siswa mengerjakan layanan atau produk nyata dengan alur kerja dan standar mutu yang mendekati dunia usaha.'),
    ('cards', [(NEWS[2]['t'], NEWS[2]['d'], NEWS[2]['slug'] + '.html')]), ('officialcat', 'Lihat kabar TEFA di situs resmi', CATS(46))])
page('kemitraan', 'Kemitraan Industri', 'Humas & BKK', 'Kerja sama dengan dunia usaha dan dunia industri.', [
    ('p', 'SMK Tamansiswa Mojokerto menjalin kerja sama dengan dunia usaha dan dunia industri agar pembelajaran sesuai kebutuhan kerja. Salah satu bentuknya adalah TEFA bersama bengkel resmi Suzuki Mojokerto.'),
    ('cards', [('Teaching Factory', 'Praktik berstandar industri.', 'tefa.html'), ('Bursa Kerja Khusus', 'Penyaluran lulusan ke dunia kerja.', 'bkk.html')])])
page('bkk', 'Bursa Kerja Khusus (BKK)', 'Humas & BKK', 'Menghubungkan lulusan dengan dunia usaha dan dunia industri.', [
    ('p', 'Bursa Kerja Khusus (BKK) siap mengantar lulusan SMK Tamansiswa Mojokerto ke dunia usaha dan dunia industri. BKK menjadi jembatan antara sekolah, alumni, dan perusahaan.'),
    ('cta', 'Perusahaan atau alumni ingin berkoordinasi dengan BKK?', 'Hubungi sekolah', 'kontak.html')])
page('alumni', 'Info Alumni', 'Humas & BKK', 'Kabar dan kegiatan alumni.', [('p', 'Alumni adalah wajah sekolah di dunia kerja dan perguruan tinggi. Halaman ini menampung kabar alumni serta informasi yang berguna bagi lulusan.'), ('officialcat', 'Lihat Info Alumni di situs resmi', CATS(25))])

page('kurikulum', 'Kurikulum', 'Akademik', 'Pembelajaran kejuruan yang terarah.', [
    ('p', 'Pembelajaran di SMK Tamansiswa Mojokerto memadukan mata pelajaran umum dan kejuruan. Siswa berlatih di kelas dan di bengkel atau laboratorium sesuai paket keahliannya.'),
    ('cards', [(p['t'] + ' (' + p['code'] + ')', 'Lihat bidang yang dipelajari.', p['slug'] + '.html') for p in PROG]),
    ('note', 'Dokumen kurikulum terbaru dapat ditanyakan ke sekolah lewat halaman <a href="kontak.html">Kontak</a>.')])
page('fasilitas', 'Fasilitas dan Laboratorium', 'Akademik', 'Sarana belajar dan praktik.', [
    ('p', 'Setiap paket keahlian memiliki ruang praktik yang mendukung pembelajaran, ditambah Teaching Factory untuk bidang otomotif.'),
    ('ul', ['Ruang praktik kelistrikan (TITL)', 'Bengkel pemesinan (TPM)', 'Bengkel kendaraan ringan dan TEFA (TKR)', 'Laboratorium komputer dan jaringan (TJKT)']),
    ('officialcat', 'Lihat Fasilitas di situs resmi', OFF + '?cat=1')])

page('galeri', 'Galeri Foto', 'Media', 'Dokumentasi kegiatan sekolah.', [('gallery',)])
page('galeri-video', 'Galeri Video', 'Media', 'Video kegiatan di kanal YouTube resmi sekolah.', [
    ('p', 'Video kegiatan SMK Tamansiswa Mojokerto diunggah di kanal YouTube resmi sekolah.'), ('cta', 'Tonton video terbaru kami', 'Buka kanal YouTube', S['yt'])])
page('kontak', 'Kontak', 'Kontak', 'Hubungi SMK Tamansiswa Mojokerto.', [('form_kontak',)])

MENU = [
    ('Beranda', 'index.html', None),
    ('Profil', None, [('Sambutan Kepala Sekolah', 'sambutan'), ('Visi dan Misi', 'visi-misi'), ('Struktur Organisasi', 'struktur-organisasi'), ('Data Sekolah', 'data-sekolah'), ('Peta Lokasi', 'peta-lokasi')]),
    ('Program Keahlian', None, [(p['t'] + ' (' + p['code'] + ')', p['slug']) for p in PROG]),
    ('SPMB 2026', None, [('Informasi SPMB', 'spmb'), ('Alur Pendaftaran', 'spmb-alur'), ('Pertanyaan Umum', 'spmb-faq'), ('Hubungi Panitia', 'spmb-daftar')]),
    ('Akademik', None, [('Kurikulum', 'kurikulum'), ('Fasilitas dan Laboratorium', 'fasilitas'), ('LMS E-Learning', 'http://lms.smktamansiswamjk.sch.id/'), ('Info Kelulusan', 'http://lulus.smktamansiswamjk.sch.id/')]),
    ('Kesiswaan', None, [('OSIS dan PPTS', 'osis'), ('Ekstrakurikuler', 'ekstrakurikuler'), ('E-Sport', 'esport'), ('Al Banjari', 'al-banjari'), ('Tamansiswa Sport Competition', 'tsc'), ('Prestasi Siswa', 'prestasi')]),
    ('Humas & BKK', None, [('Teaching Factory (TEFA)', 'tefa'), ('Kemitraan Industri', 'kemitraan'), ('Bursa Kerja Khusus', 'bkk'), ('Info Alumni', 'alumni')]),
    ('Media', None, [('Berita', 'berita'), ('Pengumuman', 'pengumuman'), ('Agenda dan Jejak Kegiatan', 'agenda'), ('Buletin Adiwiyata', 'buletin-adiwiyata'), ('Galeri Foto', 'galeri'), ('Galeri Video', 'galeri-video')]),
    ('Kontak', 'kontak.html', None),
]
CHEV = '<svg class="chev" viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M2 4l4 4 4-4"/></svg>'

def md(s):  # **tebal** sederhana
    out, parts = '', s.split('**')
    for i, t in enumerate(parts): out += ('<strong>%s</strong>' if i % 2 else '%s') % t
    return out
def href(slug): return slug if slug.startswith('http') else slug + '.html'

def nav_html(cur_group, cur_slug):
    li = ''
    for label, link, subs in MENU:
        if subs is None:
            a = ' class="active"' if (link == cur_slug + '.html' or (cur_slug == 'index' and link == 'index.html')) else ''
            li += '<li%s><a href="%s">%s</a></li>' % (a, link, label)
        else:
            act = ' active' if label == cur_group else ''
            items = ''
            for t, s in subs:
                ext = s.startswith('http'); cur = ' class="cur"' if s == cur_slug else ''
                items += '<li><a href="%s"%s%s>%s%s</a></li>' % (href(s), cur, ' target="_blank" rel="noopener"' if ext else '', H.escape(t), '<span class="ext">↗</span>' if ext else '')
            li += '<li class="has-sub%s"><button type="button" aria-expanded="false" aria-haspopup="true">%s%s</button><ul class="sub">%s</ul></li>' % (act, label, CHEV, items)
    return li

def head(title, desc):
    return ('<!doctype html><html lang="id"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            '<title>%s</title><meta name="description" content="%s"><link rel="icon" href="assets/logo.png">'
            '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
            '<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">'
            '<link rel="stylesheet" href="css/style.css"></head><body>') % (H.escape(title), H.escape(desc))

def top_and_header(cur_group, cur_slug):
    soc = ''.join('<a href="%s" target="_blank" rel="noopener" aria-label="%s">%s</a>' % (u, n, k) for k, n, u in SOC)
    return ('<a class="skip" href="#main">Lewati ke konten</a>'
            '<div class="topbar"><div class="wrap"><div class="left"><span>📞 <a href="tel:%s">%s</a></span><span>✉ <a href="mailto:%s">%s</a></span><span>WhatsApp <a href="https://wa.me/%s" target="_blank" rel="noopener">%s</a></span></div>'
            '<div class="right"><a href="http://lms.smktamansiswamjk.sch.id/" target="_blank" rel="noopener">LMS</a><a href="http://lulus.smktamansiswamjk.sch.id/" target="_blank" rel="noopener">Info Kelulusan</a><a href="bkk.html">BKK</a><div class="social">%s</div></div></div></div>'
            '<header class="header"><div class="wrap"><a class="brand" href="index.html"><img src="assets/logo.png" alt="Logo SMK Tamansiswa Mojokerto"><span><b>SMK Tamansiswa</b><small>Mojokerto</small></span></a>'
            '<ul class="nav" id="nav">%s</ul>'
            '<div class="header-cta"><button class="icon-btn" data-search aria-label="Cari di website"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg></button>'
            '<a class="btn" href="spmb.html">Daftar SPMB</a>'
            '<button class="icon-btn burger" id="burger" aria-label="Buka menu" aria-expanded="false"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button></div></div></header>'
            ) % (S['tel'], S['phone'], S['email'], S['email'], S['wa_intl'], S['wa'], soc, nav_html(cur_group, cur_slug))

def footer():
    soc = ''.join('<a href="%s" target="_blank" rel="noopener" aria-label="%s" style="display:inline-grid;width:34px;height:34px;place-items:center;border-radius:50%%;background:rgba(255,255,255,.12);margin-right:6px;font-size:12px;font-weight:700">%s</a>' % (u, n, k) for k, n, u in SOC)
    return ('<footer class="footer"><div class="wrap"><div class="cols">'
            '<div><h4>Informasi</h4><ul><li><a href="index.html">Beranda</a></li><li><a href="berita.html">Berita Terbaru</a></li><li><a href="pengumuman.html">Pengumuman</a></li><li><a href="agenda.html">Agenda</a></li><li><a href="galeri.html">Galeri</a></li><li><a href="spmb.html">SPMB 2026</a></li></ul></div>'
            '<div><h4>Aplikasi Sistem</h4><ul><li><a href="http://lms.smktamansiswamjk.sch.id/" target="_blank" rel="noopener">LMS E-Learning ↗</a></li><li><a href="http://lulus.smktamansiswamjk.sch.id/" target="_blank" rel="noopener">Info Kelulusan ↗</a></li><li><a href="bkk.html">Bursa Kerja Khusus</a></li><li><a href="tefa.html">Teaching Factory</a></li></ul></div>'
            '<div><h4>Kontak Kami</h4><p><b>SMK Tamansiswa Mojokerto</b><br>%s</p><p>Telp: <a href="tel:%s">%s</a><br>WhatsApp: <a href="https://wa.me/%s" target="_blank" rel="noopener">%s</a><br>Email: <a href="mailto:%s">%s</a></p></div>'
            '<div><h4>Tentang Kami</h4><p>SMK Tamansiswa Mojokerto adalah sekolah menengah kejuruan swasta di bawah naungan Yayasan Persatuan Perguruan Tamansiswa Cabang Mojokerto. %s.</p><div>%s</div></div>'
            '</div></div><div class="copy">© <span id="year">2026</span> SMK Tamansiswa Mojokerto. Redesain untuk tugas Perancangan Interaksi. Data sekolah bersumber dari situs resmi dan Kemendikdasmen.</div></footer>'
            '<div class="fab"><a class="wa" href="https://wa.me/%s?text=%s" target="_blank" rel="noopener" aria-label="Chat WhatsApp">WA</a><button class="up" id="up" aria-label="Kembali ke atas">↑</button></div>'
            '<div class="searchlay" id="searchlay" role="dialog" aria-label="Cari"><div class="panel"><input id="searchinput" type="search" placeholder="Cari halaman, misalnya SPMB atau TEFA" aria-label="Kata kunci"><ul id="searchres"></ul></div></div>'
            '<div class="lightbox" id="lightbox" role="dialog" aria-label="Pratinjau foto"><button aria-label="Tutup">×</button><figure><img alt=""><figcaption></figcaption></figure></div>'
            '<script src="js/index.js"></script><script src="js/main.js"></script></body></html>'
            ) % (S['addr'], S['tel'], S['phone'], S['wa_intl'], S['wa'], S['email'], S['email'], S['motto'], soc, S['wa_intl'], 'Saya%20ingin%20informasi%20seputar%20sekolah%20dan%20SPMB')

def card_news(n, cls=''):
    return ('<article class="card" data-cat="%s"><a class="thumb" href="%s.html"><img src="%s" alt="" loading="lazy" onerror="this.style.display=\'none\'"></a><div class="body"><span class="badge" style="align-self:flex-start">%s</span><span class="meta">%s</span><h3><a href="%s.html">%s</a></h3><p>%s</p><a class="more" href="%s.html">Baca selengkapnya →</a></div></article>'
            % (n['cat'], n['slug'], n['img'], n['cat'], n['d'], n['slug'], H.escape(n['t']), H.escape(n['sum']), n['slug']))

def field(label, name, typ='text', req=True, ph='', opts=None, extra=''):
    star = ' <span style="color:#c0392b">*</span>' if req else ''
    if typ == 'select':
        ctl = '<select id="%s" name="%s"%s><option value="">Pilih…</option>%s</select>' % (name, name, ' required' if req else '', ''.join('<option>%s</option>' % o for o in opts))
    elif typ == 'textarea':
        ctl = '<textarea id="%s" name="%s" rows="4" placeholder="%s"%s></textarea>' % (name, name, ph, ' required' if req else '')
    else:
        ctl = '<input id="%s" name="%s" type="%s" placeholder="%s"%s%s>' % (name, name, typ, ph, ' required' if req else '', extra)
    return '<div class="field" data-label="%s"><label for="%s">%s%s</label>%s<div class="msg" role="alert"></div></div>' % (label, name, label, star, ctl)

SUCCESS = '<div class="success" role="status"><b>Data sudah siap.</b> Tekan tombol di bawah untuk mengirimkannya ke WhatsApp sekolah.<br><br><a class="btn sm" href="#" target="_blank" rel="noopener">Kirim lewat WhatsApp</a></div>'

def block(b):
    k = b[0]
    if k == 'p': return '<p>%s</p>' % md(b[1])
    if k == 'h': return '<h2>%s</h2>' % b[1]
    if k == 'ul': return '<ul>%s</ul>' % ''.join('<li>%s</li>' % md(x) for x in b[1])
    if k == 'note': return '<div class="note">%s</div>' % b[1]
    if k == 'kv': return '<table class="kv"><tbody>%s</tbody></table>' % ''.join('<tr><th scope="row">%s</th><td>%s</td></tr>' % (a, c) for a, c in b[1])
    if k == 'steps': return '<ol class="steps">%s</ol>' % ''.join('<li><b>%s</b>%s</li>' % (a, c) for a, c in b[1])
    if k == 'faq': return '<div class="faq">%s</div>' % ''.join('<details><summary>%s</summary><p>%s</p></details>' % (q, a) for q, a in b[1])
    if k == 'tl': return '<div class="tl">%s</div>' % ''.join('<div class="it"><div class="d">%s</div><h3 style="font-size:18px;margin:2px 0 4px">%s</h3><p>%s</p></div>' % x for x in b[1])
    if k == 'cards': return '<div class="grid g2" style="margin:12px 0 8px">%s</div>' % ''.join('<a class="card" href="%s" style="color:inherit"><div class="body"><h3>%s</h3><p>%s</p><span class="more">Buka →</span></div></a>' % (h, t, x) for t, x, h in b[1])
    if k == 'cta':
        ext = ' target="_blank" rel="noopener"' if b[3].startswith('http') else ''
        return '<div class="note" style="display:flex;justify-content:space-between;align-items:center;gap:16px;flex-wrap:wrap"><span><b>%s</b></span><a class="btn sm" href="%s"%s>%s</a></div>' % (b[1], b[3], ext, b[2])
    if k == 'officialcat': return '<p><a class="btn sec" href="%s" target="_blank" rel="noopener">%s ↗</a></p>' % (b[2], b[1])
    if k == 'map':
        return ('<div class="map"><iframe title="Peta lokasi SMK Tamansiswa Mojokerto" loading="lazy" src="https://www.openstreetmap.org/export/embed.html?bbox=112.4478%2C-7.4633%2C112.4578%2C-7.4533&amp;layer=mapnik&amp;marker=-7.4583%2C112.4528"></iframe></div>'
                '<p><a href="https://www.openstreetmap.org/?mlat=-7.4583&amp;mlon=112.4528#map=17/-7.4583/112.4528" target="_blank" rel="noopener">Lihat peta lebih besar</a></p>')
    if k == 'kepsek':
        return ('<div class="quote"><img class="ph" src="%s" alt="%s" onerror="this.style.opacity=0"><div><b style="font-size:18px">%s</b><br><span style="color:#4b5e54">Kepala Sekolah SMK Tamansiswa Mojokerto</span></div></div><br>' % (KS_FOTO, KS, KS))
    if k == 'org':
        return ('<div class="org"><div class="node top">Kepala Sekolah<small>%s</small></div><div class="line"></div>'
                '<div class="row"><div class="node">Wakil Kepala Sekolah<small>Kurikulum</small></div><div class="node">Wakil Kepala Sekolah<small>Kesiswaan</small></div><div class="node">Wakil Kepala Sekolah<small>Humas dan Industri</small></div><div class="node">Wakil Kepala Sekolah<small>Sarana Prasarana</small></div></div><div class="line"></div>'
                '<div class="row">%s</div><div class="line"></div><div class="row"><div class="node">Tata Usaha</div><div class="node">Bimbingan Konseling</div><div class="node">Bursa Kerja Khusus</div></div></div>'
                '<div class="note">Bagan di atas menunjukkan susunan peran. Nama pejabat selain Kepala Sekolah tercantum di bagan resmi sekolah.</div>') % (KS, ''.join('<div class="node">Kepala Program<small>%s</small></div>' % p['code'] for p in PROG))
    if k == 'ann':
        return '<div class="faq">%s</div>' % ''.join('<details%s><summary>%s <small style="color:#8a9b92;font-weight:500">· %s</small></summary><p>%s</p></details>' % (' open' if i == 0 else '', a['t'], a['d'], md(a['body'])) for i, a in enumerate(ANN))
    if k == 'news_list':
        cats = sorted(set(n['cat'] for n in NEWS))
        ch = '<button class="chip on" data-cat="all">Semua</button>' + ''.join('<button class="chip" data-cat="%s">%s</button>' % (c, c) for c in cats)
        return ('<div class="searchbox"><input id="newsQ" type="search" placeholder="Cari berita…" aria-label="Cari berita" style="flex:1;font:15px var(--font);padding:11px 14px;border:1.5px solid var(--border);border-radius:10px"></div><div class="filters">%s</div>'
                '<div class="grid g2" id="newsGrid">%s</div><p id="newsEmpty" style="display:none">Tidak ada berita yang cocok.</p>') % (ch, ''.join(card_news(n) for n in NEWS))
    if k == 'gallery':
        return ('<div class="gallery">%s</div><p style="margin-top:16px;color:#4b5e54;font-size:14px">Klik foto untuk memperbesar. Foto berasal dari berita di situs resmi sekolah.</p>'
                % ''.join('<button type="button" data-cap="%s"><img src="%s" alt="%s" loading="lazy" onerror="this.style.display=\'none\'"><span>%s</span></button>' % (H.escape(n['t']), n['img'], H.escape(n['t']), H.escape(n['t'])) for n in NEWS))
    if k == 'form_kontak':
        return ('<div class="grid g2" style="align-items:start"><div><h2>Kirim pesan</h2><form class="form" data-wa="Halo SMK Tamansiswa Mojokerto, saya ingin bertanya." novalidate>%s%s%s%s<button class="btn" type="submit">Siapkan pesan</button></form>%s</div>'
                '<div><h2>Informasi kontak</h2><table class="kv"><tbody><tr><th>Alamat</th><td>%s</td></tr><tr><th>Telepon</th><td><a href="tel:%s">%s</a></td></tr><tr><th>WhatsApp</th><td><a href="https://wa.me/%s" target="_blank" rel="noopener">%s</a></td></tr><tr><th>Email</th><td><a href="mailto:%s">%s</a></td></tr></tbody></table>'
                '<div class="map"><iframe title="Peta lokasi" loading="lazy" src="https://www.openstreetmap.org/export/embed.html?bbox=112.4478%%2C-7.4633%%2C112.4578%%2C-7.4533&amp;layer=mapnik&amp;marker=-7.4583%%2C112.4528"></iframe></div></div></div>'
                ) % (field('Nama', 'nama', ph='Nama lengkap'), field('Email', 'email', 'email', ph='nama@email.com'), field('Topik', 'topik', 'select', opts=['SPMB', 'Program keahlian', 'BKK dan kerja sama', 'Lainnya']), field('Pesan', 'pesan', 'textarea', ph='Tulis pertanyaanmu'),
                     SUCCESS, S['addr'], S['tel'], S['phone'], S['wa_intl'], S['wa'], S['email'], S['email'])
    if k == 'form_spmb':
        return ('<form class="form" data-wa="Halo panitia SPMB SMK Tamansiswa Mojokerto, saya ingin mendaftar." novalidate>%s%s%s%s%s<button class="btn" type="submit">Siapkan pesan</button></form>%s'
                '<div class="note">Formulir ini tidak menyimpan data di server. Data hanya dikirim lewat WhatsApp setelah kamu menekan tombol kirim.</div>'
                ) % (field('Nama calon murid', 'nama', ph='Nama lengkap'), field('Asal SMP/MTs', 'asal', ph='Nama sekolah asal'), field('Nomor WhatsApp', 'hp', 'tel', ph='081234567890', extra=' data-phone="1"'),
                     field('Pilihan jurusan', 'jurusan', 'select', opts=[p['t'] + ' (' + p['code'] + ')' for p in PROG]), field('Pertanyaan (opsional)', 'tanya', 'textarea', False, 'Tulis pertanyaanmu'), SUCCESS)
    return ''

def aside(group, slug):
    lst = ''
    for label, link, subs in MENU:
        if label == group and subs:
            for t, s in subs:
                ext = s.startswith('http')
                lst += '<li><a href="%s"%s%s>%s</a></li>' % (href(s), ' class="cur"' if s == slug else '', ' target="_blank" rel="noopener"' if ext else '', H.escape(t))
    box = '<div class="box"><h4>%s</h4><ul>%s</ul></div>' % (group, lst) if lst else ''
    return ('<aside class="aside">%s<div class="box"><h4>Butuh bantuan?</h4><p style="font-size:14px;color:#4b5e54">Tanyakan langsung ke panitia atau admin sekolah.</p><a class="btn sm" href="https://wa.me/%s" target="_blank" rel="noopener">Chat WhatsApp</a></div>'
            '<div class="box"><h4>Daftar SPMB 2026</h4><p style="font-size:14px;color:#4b5e54">Gelombang Inden, potongan daftar ulang Rp 400.000.</p><a class="btn sm sec" href="spmb.html">Lihat informasi</a></div></aside>') % (box, S['wa_intl'])

def write(name, content):
    with open(os.path.join(OUT, name), 'w', encoding='utf-8') as f: f.write(content)

def inner(slug, p, crumbs=None, extra=''):
    crumb = '<a href="index.html">Beranda</a> › %s › %s' % (p['g'], H.escape(p['t']))
    body = ''.join(block(b) for b in p['b'])
    return (head(p['t'] + ' — ' + S['name'], p['lead']) + top_and_header(p['g'], slug) +
            '<main id="main"><div class="pagehero"><div class="wrap"><div class="crumb">%s</div><h1>%s</h1><p>%s</p></div></div><div class="wrap layout"><div class="content">%s</div>%s</div></main>' % (crumb, H.escape(p['t']), H.escape(p['lead']), body, aside(p['g'], slug)) + footer())

# ---------------------------------------------------------------- HALAMAN
for slug, p in PAGES.items(): write(slug + '.html', inner(slug, p))

for n in NEWS:
    others = ''.join('<li><a href="%s.html">%s</a></li>' % (o['slug'], H.escape(o['t'])) for o in NEWS if o is not n)
    body = ('<div class="content"><img src="%s" alt="" style="border-radius:14px;width:100%%;max-height:420px;object-fit:cover;margin-bottom:20px" onerror="this.style.display=\'none\'">%s<p><a class="btn sec" href="%s" target="_blank" rel="noopener">Baca artikel di situs resmi ↗</a></p></div>'
            '<aside class="aside"><div class="box"><h4>Berita lainnya</h4><ul>%s</ul></div></aside>') % (n['img'], ''.join('<p>%s</p>' % md(x) for x in n['body']), n['off'], others)
    write(n['slug'] + '.html', head(n['t'], n['sum']) + top_and_header('Media', 'berita') +
          '<main id="main"><div class="pagehero"><div class="wrap"><div class="crumb"><a href="index.html">Beranda</a> › <a href="berita.html">Berita</a> › %s</div><h1 style="font-size:30px">%s</h1><p>%s · %s</p></div></div><div class="wrap layout">%s</div></main>' % (n['cat'], H.escape(n['t']), n['d'], n['cat'], body) + footer())

# 404
write('404.html', head('Halaman tidak ditemukan', 'Halaman tidak ditemukan') + top_and_header('', '404') + '<main id="main" class="wrap" style="padding:96px 24px;text-align:center"><h1>Halaman tidak ditemukan</h1><p>Alamat yang kamu buka tidak ada. Coba cari lewat tombol kaca pembesar atau kembali ke beranda.</p><a class="btn" href="index.html">Ke Beranda</a></main>' + footer())

# Beranda
slides = [
    ('Selamat Datang', 'SMK Tamansiswa Mojokerto', 'Religius, Disiplin, Tertib, Bahagia. Sekolah kejuruan yang menyiapkan lulusan siap kerja, wirausaha, dan melanjutkan pendidikan.', 'Daftar SPMB 2026', 'spmb.html', 'Profil sekolah', 'sambutan.html', None),
    ('SPMB 2026/2027', 'Gelombang Inden sudah dibuka', 'Potongan daftar ulang Rp 400.000. Kuota terbatas, segera hubungi panitia lewat WhatsApp ' + S['wa'] + '.', 'Lihat informasi SPMB', 'spmb.html', 'Hubungi panitia', 'spmb-daftar.html', None),
    ('Teaching Factory', 'TEFA bersama bengkel resmi Suzuki Mojokerto', 'Siswa berlatih dengan alur kerja dan standar mutu industri, langsung di sekolah.', 'Tentang TEFA', 'tefa.html', 'Baca beritanya', 'berita-peresmian-tefa.html', NEWS[2]['img']),
    ('Bursa Kerja Khusus', 'Mengantar lulusan ke dunia kerja', 'BKK siap menyalurkan lulusan SMK Tamansiswa Mojokerto ke dunia usaha dan dunia industri.', 'Tentang BKK', 'bkk.html', 'Kemitraan industri', 'kemitraan.html', NEWS[3]['img']),
]
sl = ''.join('<div class="slide">%s<div class="shade"></div><div class="wrap"><div class="in"><span class="eyebrow">%s</span><%s>%s</%s><p>%s</p><div class="cta"><a class="btn" style="background:#e0b528;border-color:#e0b528;color:#0f2e22" href="%s">%s</a><a class="btn ghost" href="%s">%s</a></div></div></div></div>' %
             ('<img class="bg" src="%s" alt="" onerror="this.style.display=\'none\'">' % im if im else '', e, 'h1' if i == 0 else 'h2', t, 'h1' if i == 0 else 'h2', d, l1, c1, l2, c2) for i, (e, t, d, c1, l1, c2, l2, im) in enumerate(slides))
info = [('📝', 'SPMB 2026', 'Gelombang Inden', 'spmb.html'), ('🎓', 'Program Keahlian', '4 jurusan', 'program-titl.html'), ('💼', 'BKK', 'Penyaluran kerja', 'bkk.html'), ('📍', 'Peta Lokasi', 'Wates, Magersari', 'peta-lokasi.html')]
infobar = ''.join('<a href="%s"><span class="ic">%s</span><span>%s<small>%s</small></span></a>' % (u, i, t, s) for i, t, s, u in info)
ann_cards = ''.join('<a class="card" href="pengumuman.html" style="color:inherit"><div class="body"><span class="badge" style="align-self:flex-start">%s</span><h3>%s</h3><p>%s</p><span class="more">Selengkapnya →</span></div></a>' % (a['d'], a['t'], md(a['body']).replace('<strong>', '').replace('</strong>', '')) for a in ANN)
prog_cards = ''.join('<article class="card"><a class="thumb" href="%s.html"><span class="mono">%s</span></a><div class="body"><h3><a href="%s.html">%s</a></h3><p>%s</p><a class="more" href="%s.html">Lihat program →</a></div></article>' % (p['slug'], p['code'], p['slug'], p['t'], p['lead'], p['slug']) for p in PROG)
ticker = 'Salam dan Bahagia. SPMB SMK Tamansiswa Mojokerto Tahun Ajaran 2026/2027 Gelombang Inden sudah dibuka. Potongan daftar ulang sebesar Rp 400.000. Jangan sampai kehabisan kuota. Bursa Kerja Khusus (BKK) siap mengantar lulusan ke dunia usaha dan dunia industri. Paket keahlian: TITL, TPM, TKR, dan TJKT.'
home = (head('SMK Tamansiswa Mojokerto — ' + S['motto'], 'Website resmi SMK Tamansiswa Mojokerto: SPMB, program keahlian, berita, BKK, dan TEFA.') + top_and_header('', 'index') +
        '<div class="ticker"><div class="wrap"><span class="tag">Info Sekolah</span><div class="track"><span>%s</span></div></div></div>' % ticker +
        '<main id="main"><section class="hero" aria-label="Sorotan"><div class="slides">%s</div><button class="arrow prev" aria-label="Sebelumnya">‹</button><button class="arrow next" aria-label="Berikutnya">›</button><div class="dots"></div></section>' % sl +
        '<div class="wrap"><div class="infobar">%s</div></div>' % infobar +
        '<section class="sec"><div class="wrap profil"><div><span class="eyebrow-t">Tentang sekolah</span><h2>Selamat datang di SMK Tamansiswa Mojokerto</h2><p>Kami sekolah menengah kejuruan swasta di bawah naungan Yayasan Persatuan Perguruan Tamansiswa Cabang Mojokerto. Dengan moto <b>Religius, Disiplin, Tertib, Bahagia</b>, kami menyiapkan lulusan yang kompeten dan berakhlak.</p>'
        '<div class="pill-row"><span class="pill">TITL</span><span class="pill">TPM</span><span class="pill">TKR</span><span class="pill">TJKT</span></div>'
        '<a class="btn" href="visi-misi.html">Visi dan Misi</a> <a class="btn sec" href="sambutan.html">Sambutan Kepala Sekolah</a>'
        '<div class="quote"><img class="ph" src="%s" alt="%s" onerror="this.style.opacity=0"><div><b>%s</b><br><span style="color:#4b5e54">Kepala Sekolah</span></div></div></div>' % (KS_FOTO, KS, KS) +
        '<div class="video"><div class="ph"><div><div style="font-size:44px">▶</div><b style="font-size:18px">Profil SMK Tamansiswa Mojokerto</b><p style="margin:8px 0 18px;opacity:.9">Tonton video kegiatan sekolah di kanal YouTube resmi.</p><a class="btn" style="background:#e0b528;border-color:#e0b528;color:#0f2e22" href="%s" target="_blank" rel="noopener">Tonton di YouTube</a></div></div></div></div></section>' % S['yt'] +
        '<section class="sec alt"><div class="wrap"><div class="sec-head"><div><span class="eyebrow-t">Informasi sekolah</span><h2>Berita Terbaru</h2></div><a class="btn sec sm" href="berita.html">Lihat semua</a></div><div class="grid g4">%s</div></div></section>' % ''.join(card_news(n) for n in NEWS) +
        '<section class="sec"><div class="wrap"><div class="sec-head"><div><span class="eyebrow-t">Informasi penting</span><h2>Pengumuman</h2></div><a class="btn sec sm" href="pengumuman.html">Lihat semua</a></div><div class="grid g3">%s</div></div></section>' % ann_cards +
        '<section class="sec alt"><div class="wrap"><div class="sec-head"><div><span class="eyebrow-t">Pilih masa depanmu</span><h2>Kompetensi Keahlian</h2></div><a class="btn sec sm" href="spmb.html">Daftar SPMB</a></div><div class="grid g4">%s</div></div></section>' % prog_cards +
        '<section class="sec"><div class="wrap"><div class="sec-head"><div><span class="eyebrow-t">Dokumentasi</span><h2>Galeri Kegiatan</h2></div><a class="btn sec sm" href="galeri.html">Buka galeri</a></div><div class="gallery">%s</div></div></section>' % ''.join('<button type="button" data-cap="%s"><img src="%s" alt="%s" loading="lazy" onerror="this.style.display=\'none\'"><span>%s</span></button>' % (H.escape(n['t']), n['img'], H.escape(n['t']), H.escape(n['t'])) for n in NEWS[:3]) +
        '<section class="sec" style="background:linear-gradient(120deg,#0f2e22,#157347);color:#fff"><div class="wrap" style="display:flex;justify-content:space-between;align-items:center;gap:24px;flex-wrap:wrap"><div><h2 style="color:#fff;margin-bottom:6px">Mari gabung bersama keluarga besar Tamansiswa</h2><p style="margin:0;opacity:.92">SPMB 2026/2027 Gelombang Inden: potongan daftar ulang Rp 400.000.</p></div><a class="btn" style="background:#e0b528;border-color:#e0b528;color:#0f2e22" href="spmb-daftar.html">Daftar sekarang</a></div></section></main>' + footer())
write('index.html', home)

# indeks pencarian
idx = [dict(t='Beranda', g='Beranda', u='index.html')] + [dict(t=p['t'], g=p['g'], u=s + '.html') for s, p in PAGES.items()] + [dict(t=n['t'], g='Berita', u=n['slug'] + '.html') for n in NEWS]
write('js/index.js', 'window.SITE_INDEX=' + json.dumps(idx, ensure_ascii=False) + ';')
print('OK', len(PAGES) + len(NEWS) + 2, 'halaman')
