# Website SMK Tamansiswa Mojokerto (redesain)

Cara membuka: klik dua kali `index.html`. Tidak perlu server atau instalasi.
Berjalan dengan HTML, CSS, dan JavaScript biasa. Font memakai Google Fonts, jadi sambungkan internet agar tampil sempurna.

## Struktur
- `index.html` beranda (carousel, info bar, profil, berita, pengumuman, kompetensi keahlian, galeri, CTA SPMB)
- 37 halaman lain: Profil (5), Program Keahlian (4), SPMB (4), Akademik, Kesiswaan (6), Humas & BKK (4), Media (berita, pengumuman, agenda, buletin, galeri), Kontak, 404
- `css/style.css` token warna, tipografi, komponen (selaras dengan design system di Figma)
- `js/main.js` menu dropdown dan hamburger, carousel, pencarian, filter berita, lightbox, validasi form
- `build.py` generator. Semua teks ada di bagian DATA. Ubah, lalu jalankan `python3 build.py` untuk membuat ulang HTML.
- `assets/logo.png` logo yang kamu berikan

## Data asli (diambil dari situs resmi dan Kemendikdasmen)
Nama sekolah dan moto, telepon 0321-321206, WhatsApp 081330609207, email, akun media sosial, kepala sekolah,
struktur menu, 4 program keahlian (TITL, TPM, TKR, TJKT), 4 berita beserta tanggalnya, info PRA MPLS (11 Juli 2026, 07.30 WIB),
SPMB Gelombang Inden (potongan daftar ulang Rp 400.000), TEFA bersama bengkel Suzuki Mojokerto, BKK,
dan data sekolah (NPSN 20534784, alamat, naungan yayasan, NPYP, No. SK pendirian, koordinat).
Foto berita dimuat langsung dari situs resmi sekolah. Jika gagal dimuat, kartu menampilkan latar hijau.

## Data yang masih perlu kamu cek dan ganti
Halaman resmi sekolah memblokir pengambilan otomatis, jadi teks berikut disusun dari moto dan informasi umum, bukan disalin:
- Visi dan Misi, Sambutan Kepala Sekolah (sumber resmi: ?p=126 dan ?p=87)
- Uraian 4 program keahlian (bidang yang dipelajari dan prospek), alur pendaftaran, FAQ
- Struktur organisasi (hanya peran, tanpa nama selain Kepala Sekolah)
- Teks Ekskul, Kurikulum, Fasilitas, OSIS (tiap halaman punya tombol ke arsip resmi)
- Ticker "Info Sekolah" tidak memuat tanggal gelombang karena info lama sudah lewat. Perbarui sesuai panitia.
Cara mengganti: buka `build.py`, ubah teks di bagian DATA/PAGES, jalankan `python3 build.py`.

## Deploy
Seret folder ini ke Netlify Drop (app.netlify.com/drop) atau unggah ke Vercel/GitHub Pages. Halaman utama: `index.html`.
