---
name: pedoman-pi-informatika-gunadarma-2025
description: Use when writing or auditing Gunadarma Informatika PI.
version: 1.1.0
author: Azra Hudaya, Hermes Agent
license: Proprietary
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [Gunadarma, Informatika, PI, penulisan-ilmiah, pedoman-2025]
    category: productivity
---
# Pedoman Penulisan Ilmiah Informatika Gunadarma 2025

Acuan utama: Buku Pedoman Penulisan Ilmiah 2025, Program Studi Informatika, Fakultas Teknologi Industri, Universitas Gunadarma, PDF 36 halaman. Rujukan ditulis `PDF n / cetak m`; halaman PDF 1 adalah sampul tanpa teks, halaman PDF 2 sampai 36 berangka cetak 1 sampai 35. Gunakan pedoman asli yang diberikan pengguna untuk memeriksa ulang kutipan dan aturan bila ada edisi lebih baru. Referensi tambahan `references/contoh-dan-lampiran.md` menginventarisasi seluruh 14 tema contoh dan 10 lampiran. `references/cakupan-halaman.md` memetakan seluruh 36 halaman sumber ke bagian skill ini. `references/konflik-visual-lampiran.md` merinci contoh tata letak dan ketidaksesuaian ukuran yang tidak terlihat dari ekstraksi teks. Untuk redaksi, tampilan, logo dan detail yang perlu dibaca persis, buka PDF pedoman asli. Salinan/transkripsi lengkap PDF tidak disertakan dalam distribusi publik skill ini.

Versi 1.1 menambahkan profil empiris dari 1.077 PI Informatika terindeks 2025-2026 GDLib: 148 karya inti diunduh, 64 teks penuh Bab I-IV dianalisis, dan 567 caption diagram UML dari 56 karya serta 72 halaman diagram diperiksa visual. Angka korpus dipakai sebagai default menulis, bukan pengganti pedoman. Rincian ada di `references/empirical-corpus-profile.md`, `references/writing-style-patterns.md`, `references/uml-and-diagram-conventions.md`, dan `references/agent-playbook.md`.

Status proyek: skill ini tidak resmi, dibuat oleh mahasiswa untuk membantu mahasiswa lain, dan tidak berafiliasi dengan, tidak disponsori oleh, serta tidak mewakili Universitas Gunadarma. Pedoman resmi dan instruksi pembimbing atau prodi tetap acuan utama; verifikasi aturan pengumpulan terbaru sebelum menyerahkan naskah.

## Kapan dipakai

- Memilih topik, membuat atau mengaudit PI Informatika Gunadarma berdasarkan pedoman 2025.
- Menulis atau memperbaiki sampul, bagian awal, empat bagian isi, daftar pustaka, lampiran, jurnal PI, presentasi, serta berkas sidang/pascasidang.
- Menjawab pertanyaan tentang format, isi, sitasi, bimbingan, revisi, hardcover, atau unggah perpustakaan.
- Untuk revisi DOCX pascasidang, baca dokumen Word secara berurutan termasuk tabel; periksa format font, paragraf, header tabel, bidang halaman, lalu render ke PDF dan cek halaman yang berubah. Untuk pedoman berbentuk PDF, ekstrak teks per halaman dan periksa tampilan halaman penting. Skill ini tidak mewajibkan skill eksternal tertentu.

Jangan terapkan otomatis ke skripsi S1, prodi lain, atau edisi pedoman lain. Jangan anggap contoh judul, angka halaman contoh, nama pejabat, dan teks contoh sebagai persyaratan universal. Bedakan `WAJIB` (pedoman eksplisit), `SARAN` (praktik baik), `POLA` (mayoritas korpus, bukan aturan), `CONTOH`, dan `AMBIGU`; apabila pembimbing atau administrasi memberi ketentuan terkini yang berbeda, minta bukti resmi, catat perbedaan, dan jangan diam-diam menimpa isi pedoman. Jangan pernah mengubah `POLA` menjadi `WAJIB`.

## Default empiris (pakai saat pedoman diam atau membuat draf)

Angka dari 148 karya inti dan 64 teks penuh; ini `POLA`, bukan `WAJIB`.

| Butir | Default korpus |
| --- | --- |
| Panjang | Bab I median 1.226 kata; Bab II 3.732; Bab III 7.347; Bab IV 366; bagian pokok median 80 halaman |
| Bab I | 5 subbagian; 1.1 median 5 paragraf dan 423 kata (minimal pedoman 3 alinea); 1.2 `Batasan Masalah` atau `Ruang Lingkup`; 1.4 `Metode Penelitian` |
| Judul bab | `1. PENDAHULUAN` paling banyak (64%), lalu `BAB I` dan `BAB 1`; Bab II `TINJAUAN PUSTAKA` (69%) atau `LANDASAN TEORI`; Bab III `PEMBAHASAN` atau `PERANCANGAN DAN IMPLEMENTASI`; Bab IV `PENUTUP` |
| Abstrak | Pedoman maksimum 200 kata per bahasa; korpus median 224 kata dan hanya 49% punya abstract Inggris; kata kunci lazim 4, alfabetis |
| Referensi | Median 25 entri; 62% bergaya APA; DOI 29,6%; median tahun 2024; minimal pedoman 10 entri |
| Gambar/tabel | Median 28 gambar dan 9 tabel; 82% di Bab III; 94,6% caption Title Case; 31,8% caption menulis `Gambar 3. 1` (salah) |
| UML | 46% karya inti punya UML Bab III; web 73%, mobile 67%, ML 32%; Use Case per aktor, Activity 4-8 per sistem, Class dan ERD 1 per sistem |
| Metode | Web: Waterfall/Prototype + black box + UAT; ML: CRISP-DM + accuracy/precision/recall/F1/confusion matrix; IoT: Prototype; game: black box + SUS |
| Tipografi | Times New Roman 12 pt, spasi 1,5 (20,7 pt), margin kiri 4 cm dan kanan 3 cm; inden baris pertama 1,27 cm lazim di korpus tetapi bukan ketentuan pedoman |

Cacat korpus yang paling sering: abstrak lebih dari 200 kata (70%), abstract Inggris tidak ada (51%), spasi nomor caption (32%), kata kunci di luar 3-5 (13,5%), DOI kurang (70% entri tanpa DOI), subbagian level 4 (17% karya), dan kata ganti `saya` di 28% teks penuh. Saat menulis, ikuti pedoman; saat mengaudit, tandai cacat ini.

## Alur kerja

Untuk memilih bacaan sesuai tugas, baca `references/agent-playbook.md`. Untuk menulis dari nol, baca `references/writing-style-patterns.md` dan `references/empirical-corpus-profile.md` sesudah bagian pedoman yang relevan. Untuk diagram atau UML, baca `references/uml-and-diagram-conventions.md`. Untuk audit naskah, ikuti `references/alur-audit.md` dan laporkan batas berkas yang tersedia. Untuk membuat draf naskah lengkap, termasuk inden paragraf isi, bagian awal, Daftar Isi, dan placeholder kuning yang belum terisi, baca `references/draf-dokumen.md` sebelum membuat dokumen. Untuk visual berbasis data atau lampiran kode, baca `references/visual-dan-lampiran-kode.md`: gunakan grafik hanya ketika membantu pemeriksaan hasil, lalu cetak kode yang relevan secara lengkap dan verifikasi terhadap sumber serta hasil eksekusi. Inden 1,25 cm adalah pilihan draf pengguna, bukan angka yang ditetapkan pedoman.

1. Temukan PDF pedoman dan dokumen PI versi terakhir. Pastikan dokumen benar-benar edisi Prodi Informatika 2025. Rujuk halaman PDF dan angka tercetak agar lokasi aturan bisa diverifikasi. Untuk audit format visual, baca `references/konflik-visual-lampiran.md` sebelum menilai contoh sebagai patokan.
2. Tentukan jenis tugas: perencanaan topik, penulisan, audit, sidang, atau pengumpulan. Untuk audit, buat matriks `aturan | status | bukti lokasi dokumen | halaman pedoman | tindakan` dan periksa semua butir relevan di bawah. Jangan mengklaim kelulusan hanya dari pencarian kata; cek isi, tata letak, nomor halaman, dan berkas akhir.
3. Pisahkan aturan eksplisit dari contoh. Isi variabel (identitas, tanda tangan, foto, tanggal sidang/lulus, pejabat, referensi, hasil uji, jumlah halaman, tautan program) hanya dari data nyata. Jangan membuat hasil penelitian, pustaka, tanda tangan, atau fakta administratif palsu.
4. Jika pedoman bertentangan, catat kedua halaman di bagian `Ketidakselarasan`, gunakan contoh lampiran untuk membaca maksud tanpa menyulapnya menjadi aturan, dan konfirmasi kepada pembimbing/prodi bila berdampak pada penerimaan naskah.
5. Validasi akhir: hitung referensi dan artikel jurnal/prosiding, cocokkan sitasi bolak-balik, periksa format setiap bagian, hitung halaman pokok, uji berkas sumber dan PDF akhir, lalu cek persyaratan administratif terkini pada kanal resmi sebelum pengiriman.

## 1. Ruang lingkup dan bentuk PI [PDF 4-8 / cetak 3-7]

- Mata kuliah PI melatih mahasiswa mengidentifikasi dan memecahkan masalah dari pengamatan, eksperimen, atau pengalaman kerja, lalu menuliskannya secara ilmiah dengan pengetahuan informatika. Penerapan algoritma sederhana dan pembuatan aplikasi sederhana disebut sebagai fokus latihan umum, bukan dua luaran yang wajib ada bersamaan di setiap topik. Bentuk isi dapat dipilih sepanjang memenuhi empat batasan berikut [PDF 4-5 / cetak 3-4].
- Empat batasan bentuk isi: (1) relevan dengan ilmu komputer/Informatika; (2) kedalaman dan keluasan minimal setara KKNI level 5; (3) batasan masalah realistis untuk penyelesaian dalam satu semester; (4) tidak menjiplak penelitian atau PI terdahulu [PDF 5 / cetak 4].
- Empat belas kelompok tema dan bentuk PI dicatat lengkap dalam referensi contoh. Daftarnya terbuka, bisa mengikuti perkembangan informatika serta isu transformasi digital, smart city, green computing, UMKM, edukasi inklusif. Semua contoh judul hanya ilustrasi, bukan topik yang diwajibkan [PDF 5-8 / cetak 4-7].

## 2. Struktur naskah dan bagian awal [PDF 9-12 / cetak 8-11]

Urutan tiga bagian: Bagian Awal, Bagian Isi, Bagian Akhir. Urutan awal: (1) Halaman Sampul, (2) Halaman Judul, (3) Pernyataan Orisinalitas dan Publikasi, (4) Pengesahan, (5) Abstrak, (6) Kata Pengantar, (7) Daftar Isi, (8) Daftar Tabel/Gambar/Rumus/Lampiran jika diperlukan [PDF 9 / cetak 8]. Susunan berkas terpisah untuk administrasi di PDF 22 berbeda; jangan menggantikan urutan naskah dengan daftar pengiriman tersebut.

- Sampul: singkat, jelas, tidak ambigu. Memuat Universitas Gunadarma, fakultas, logo, jenis karya `Penulisan Ilmiah`, judul, nama dan NPM, prodi, pembimbing, tujuan karya dengan redaksi `Diajukan Guna Melengkapi sebagian Syarat Dalam Mencapai Gelar Setara Sarjana Muda`, Jakarta, dan tahun pengesahan [PDF 9 / cetak 8]. Halaman judul berisi informasi serupa, simetris tengah, Times New Roman (TNR), spasi tunggal, logo diameter 6 cm; sampul menyebut tahun pengesahan sedangkan rincian halaman judul menyebut `Tahun Pembuatan skripsi`, yang tampaknya sisa redaksi dari pedoman lain, sehingga jangan menyamakan kedua istilah tanpa klarifikasi; universitas, jenis karya dan judul kapital ukuran 14 pt; fakultas, penulis, NPM, prodi, pembimbing, tujuan, kota, tahun berhuruf besar di awal kata ukuran 12 pt [PDF 9-10 / cetak 8-9]. Lihat Lampiran 1; di sana tujuan justru tidak tercetak, jadi tetap ikuti daftar unsur eksplisit.
- Pernyataan Orisinalitas dan Publikasi: nama, NPM, judul, tanggal sidang, tanggal lulus, pernyataan karya sendiri sesuai kaidah ilmiah serta izin publikasi penuh oleh universitas. TNR 12 pt, spasi 1,5, rata kiri-kanan [PDF 10 / cetak 9]. Lampiran 2 menampilkan tempat/tanggal ACC, tanda tangan penulis, dan foto diri hitam-putih berformat `3x4` (satuan tidak tertulis pada label contoh) [PDF 26 / cetak 25]. Jangan isi tanggal atau tanda tangan sebelum faktanya tersedia. Larangan kata ganti orang pada isi ilmiah tidak menghapus redaksi `saya` dalam pernyataan resmi.
- Pengesahan: judul, nama, NPM, tanggal sidang/lulus, tanda tangan pembimbing, Kasubag Sidang PI, Ketua Prodi Informatika; TNR 12 pt, spasi 1 [PDF 10 / cetak 9]. Lampiran 3 juga memuat Program Studi, posisi penandatangan, dan nama pejabat contoh [PDF 27 / cetak 26]. Cek pejabat saat dipakai.
- Abstrak: ringkas masalah, tujuan, metode, hasil, simpulan; maksimal 200 kata, satu paragraf, TNR 12 pt, spasi tunggal; bahasa Indonesia dan Inggris; sebisa mungkin dalam satu halaman jika memungkinkan [PDF 10 / cetak 9]. Di atasnya: nama dan NPM, judul, prodi, kata kunci 3 sampai 5 yang alfabetis dalam bahasa abstrak masing-masing. Di bawahnya: tahun daftar pustaka yang digunakan [PDF 11 / cetak 10]. Lampiran 4 menunjukkan baris jenis karya/prodi/fakultas/universitas/tahun lulus, ringkasan jumlah halaman `(xii + 62 + Lampiran)` sebagai CONTOH, `Daftar Pustaka (tahun awal - tahun akhir)`, dan maksimal satu halaman untuk abstrak contoh [PDF 28 / cetak 27]. Hitung ulang jumlah halaman dan rentang tahun setelah naskah final. Istilah asing selain nama dicetak miring [PDF 11 / cetak 10]. Batas 200 kata untuk abstrak per bahasa tidak diperjelas; jangan gabungkan dua bahasa menjadi satu abstrak yang tidak terbaca.
- Kata Pengantar: pengantar singkat dan terima kasih kepada pihak yang membantu; nama penerima beserta gelar akademik, sebaiknya rincikan bantuannya [PDF 11 / cetak 10]. TNR 12 pt, spasi 1,5; judul kapital tebal TNR 12 pt; jarak judul ke isi 2 x 1,5 spasi. Urutkan Rektor, Dekan, Ketua Prodi, Kasubag Sidang PI, Pembimbing, Perusahaan, Keluarga, Rekan-rekan, lalu lainnya. Untuk lima jabatan pertama, nama tanpa gelar depan diberi `Bapak/Ibu`; nama orang tua harus ditulis lengkap [PDF 11 / cetak 10]. Lampiran 5 memberi contoh pembuka, urutan pejabat, tanggal Jakarta, tanda tangan, nama penulis, bukan kewajiban menyalin prosa atau pejabat persis [PDF 29 / cetak 28].
- Daftar Isi: muat SEMUA bagian dan nomor halaman tepat, teks judul harus sama dengan naskah. TNR 12 pt spasi 1; judul setiap bab TNR 12 pt, tebal, kapital; jarak judul Daftar Isi ke isinya 3 spasi [PDF 11-12 / cetak 10-11]. Nomor dalam Lampiran 6 hanya contoh [PDF 30 / cetak 29].
- Daftar Tabel/Gambar/Rumus/Lampiran disediakan bila relevan. Pernyataan spesifik untuk Daftar Gambar: TNR 12 pt, spasi tunggal; judul daftar TNR 12 pt tebal kapital [PDF 12 / cetak 11]. Lampiran 7 menampilkan daftar Tabel, Gambar, Lampiran, tetapi bukan daftar Rumus; entri harus sesuai naskah sesungguhnya [PDF 31-33 / cetak 30-32]. Lampiran berisi data/pelengkap/hasil olahan yang mengganggu alur bila dimasukkan ke isi; kelompokkan menurut jenis seperti jadwal, tabel, pertanyaan, gambar, grafik, desain [PDF 12 / cetak 11].

## 3. Empat bagian isi dan bagian akhir [PDF 12-15 / cetak 11-14]

Bagian isi: (1) Pendahuluan, (2) Tinjauan Pustaka, (3) Pembahasan, (4) Penutup [PDF 12 / cetak 11]. Judul contoh Bagian 3 di Lampiran 6 adalah `PERANCANGAN DAN IMPLEMENTASI`, bukan kewajiban untuk semua jenis penelitian.

Bagian 1:
- Latar Belakang menjelaskan alasan pemilihan topik dengan ringkas, tajam, urut, sedikitnya tiga alinea: masalah; perkembangan teknologi yang digunakan; solusi masalah [PDF 12 / cetak 11].
- Ruang Lingkup membatasi bagian persoalan yang dikaji dengan jelas dan menurunkannya dari rumusan konkret masalah utama penelitian [PDF 13 / cetak 12]. Lampiran 6 memakai `Batasan Masalah` sebagai contoh label; jangan mengubah ketentuan isi karena nama contoh berbeda.
- Tujuan Penelitian menyatakan hasil yang diharapkan dan jawaban masalah, bukan tujuan menulis; harus terjawab dalam simpulan [PDF 13 / cetak 12].
- Metode Penelitian memaparkan semua kegiatan dan langkah tanpa menutupinya, secara kronologis dan sistematis sampai orang lain dapat mengulangi penelitian persis. Jelaskan bahan/peralatan bila ada. Untuk informatika, uraian dapat meliputi alat, algoritma/metode yang dipilih, prosedur implementasi yang mengacu pada metode itu, komponen, komputer dan perangkat lunak, diagram alur, serta pembuatan program. Alinea pertama menerangkan tahapan penelitian, alinea kedua perangkat keras dan perangkat lunak yang digunakan [PDF 13 / cetak 12].
- Sistematika Penulisan menguraikan bagian demi bagian sebagai narasi, bukan daftar bernomor [PDF 13 / cetak 12].

Bagian 2: jelaskan teori, definisi, dan konsep yang menunjang penelitian; hasil penelitian terdahulu dapat memperkuat uraian. Jika membahas alat bantu atau program, batasi pada perkembangan terkini, kelebihan, keuntungan, dan keterbatasan yang relevan; karakteristiknya harus berkaitan dengan pencapaian solusi dan tujuan penelitian, bukan uraian manual penggunaan. WAJIB memuat minimal dua artikel pendukung dari jurnal atau prosiding. Jangan gunakan Wikipedia, Blogspot, WordPress, atau sumber sejenis yang belum terjamin kebenarannya sebagai sumber tinjauan pustaka. Ikuti format rujukan Prodi Informatika [PDF 13 / cetak 12]. Untuk tugas perbandingan penelitian terdahulu atau *state of the art*, baca `references/penelitian-terdahulu.md`: contoh mahasiswa menaruh tabel dan sintesis gap, tetapi pedoman tidak mewajibkan tabel; isi sel hanya dari artikel yang telah diverifikasi.

Bagian 3: uraikan tahapan kegiatan dan hasil yang menjawab tujuan pada subbagian 1.3; gunakan kalimat informasi, bukan perintah. Bentuk pembahasan bergantung pada jenis PI, bukan daftar semua tahap yang wajib dipaksakan pada tiap topik [PDF 14 / cetak 13]. Urutan subbagian khas per tipe (web, ML, IoT, game, keamanan), default panjang, dan pola kalimat ada di `references/writing-style-patterns.md`:

- Jika PI berupa desain, analisis, atau pengembangan aplikasi/sistem desktop, web, mobile, game, atau inovasi digital, uraikan langkah sesuai jenis kegiatan yang benar-benar dilakukan. Luaran dapat berupa desain, hasil analisis, aplikasi, atau saran perbaikan hasil analisis. Jangan menyatakan implementasi aplikasi wajib untuk studi yang hanya menganalisis.
- Jika PI berupa desain, analisis, atau pengembangan keamanan komputer, jaringan, atau infrastruktur TI (contoh dalam pedoman: IoT, cloud computing, smart home, smart city), sajikan langkah dan luaran yang sesuai, seperti desain, analisis, sistem, atau saran perbaikan.
- Jika PI menerapkan konsep/teori algoritma untuk pemecahan masalah (contoh pedoman: matematika, graph, kecerdasan artifisial), jelaskan langkah implementasi, contoh, dan hasil implementasi.
- Jika PI berupa hasil kerja praktik, jelaskan kegiatan selama kerja praktik dan hasil yang diperoleh. Jangan mengarang hasil uji maupun tahap yang tidak dilakukan.

Bagian 4: Kesimpulan menjawab tujuan pada 1.3 dan hasil uji coba Bagian 3. Saran diarahkan ke pihak terkait untuk pengembangan lanjutan; rumuskan secara konstruktif, hindari kalimat yang bermakna negatif [PDF 14 / cetak 13].

Bagian akhir: Daftar Pustaka dan Lampiran [PDF 15 / cetak 14]. Minimal 10 referensi yang benar-benar dipakai. Semua sitasi dalam teks muncul di daftar pustaka dan setiap entri daftar pustaka disitasi di naskah; hindari blog; URL ditulis dengan opsi `remove hyperlink`; urut menurut pengarang dan format FTI [PDF 15 / cetak 14]. Lampiran dapat berisi penjelasan rinci, listing program dan keluaran aplikasi [PDF 15 / cetak 14].

## 4. Format halaman, teks, judul, gambar, tabel [PDF 16-18 / cetak 15-17; Lampiran 8]

- Kertas HVS putih polos 80 gram, A4. Pedoman menuliskan `21,5 cm x 29,7 cm`, padahal ukuran A4 baku tidak sama persis; jangan menyembunyikan ketidakselarasan ini [PDF 16 / cetak 15]. Margin atas/kiri 4 cm dan bawah/kanan 3 cm. Spasi tubuh 1,5; paragraph before/after 0; abstrak spasi 1 [PDF 16 / cetak 15].
- TNR: judul bagian 14 pt tebal kapital; isi 12 pt normal; subbagian 12 pt tebal. Baris format menyebut subbagian `HURUF KAPITAL`, tetapi rincian berikutnya mengatur Title Case (awal tiap kata kapital kecuali kata tugas/sambung). Contoh subbagian memakai Title Case; catat konflik, ikuti contoh sambil konfirmasi bila disyaratkan institusi [PDF 16-17 / cetak 15-16; PDF 34 / cetak 33]. Isi lampiran 8 pt spasi 1 [PDF 16 / cetak 15].
- Bagian dan subbagian memakai angka Arab mengikuti hierarki (1, 1.1, 2.2.1). Tidak boleh subbagian tunggal atau sub-subbagian tunggal pada induk yang sama. Nomor dan judul bagian di tengah, 14 pt tebal kapital; nomor dan judul subbagian dari kiri, 12 pt tebal, kapital di awal kata kecuali `di, ke, dari, yang, antara, pada, untuk, tentang, dengan, dan, atau, sejak, setelah, karena` [PDF 16-17 / cetak 15-16]. Lampiran 8: seluruh nomor subbagian di kiri; jarak judul bagian besar ke tulisan `3X enter (enter ketiga)`; jarak antar-subbagian `2X enter (enter kedua)` [PDF 34 / cetak 33]. Jangan salah baca baris kosong otomatis sebagai kebutuhan menekan Enter tiga kali pada aplikasi tertentu; cek hasil tampilan.
- Bagian awal: angka Romawi kecil di tengah bawah, 2 cm dari bawah. Halaman Judul dan Pengesahan dihitung tetapi angka tidak ditampilkan. Bagian pokok: angka Arab, halaman pertama Bagian 1 bernomor 1; halaman pertama setiap bab di tengah bawah, halaman lainnya kanan atas. Bagian akhir: nomor `L-1`, `L-2` dan seterusnya di tengah bawah [PDF 17 / cetak 16].
- Caption gambar/grafik di bawah tengah; caption tabel di atas tengah; judul kolom tabel tidak tebal; judul sampai isi tabel spasi 1. Layout tabel bisa disesuaikan; gunakan format formal tiga garis batas horizontal (borderless vertikal). Tabel bersambung ke halaman berikutnya harus memiliki judul dan kepala kolom pada tiap halaman; pedoman menunjuk `Layout > Repeat header rows`, sehingga cek apakah caption dan kepala tabel keduanya tampil sesuai maksud [PDF 17 / cetak 16]. Nomor mengikuti bagian, misalnya `Gambar 3.1` dan `Tabel 3.1`. Setiap rujukan dalam teks wajib menyebutkan nomornya secara eksplisit, bukan `gambar di atas/bawah` [PDF 17-18 / cetak 16-17]. Klasifikasi jenis tabel, diagram sistem (Flowchart, UML, Navigasi), screenshot antarmuka, dan grafik monokrom diatur rinci dalam `references/visual-dan-lampiran-kode.md` dan `references/uml-and-diagram-conventions.md`. Spasi setelah titik nomor (`Gambar 3. 1`) muncul di 31,8% caption korpus dan harus dikoreksi. Pastikan juga daftar gambar/tabel konsisten dengan naskah.

## 5. Daftar pustaka dan sitasi [PDF 18-19 / cetak 17-18]

- Daftar pustaka alfabetis tanpa nomor. Bila pengarang sama memiliki beberapa buku, urutkan terbit terlama lebih dahulu. Nama asing dibalik (`nama keluarga, nama depan`); nama pengarang Indonesia/Asia ditulis normal menurut redaksi pedoman. Semua nama pengarang lengkap; tanpa gelar [PDF 18 / cetak 17].
- Spasi 1 dalam satu entri, 2 spasi antarentri. Judul buku/artikel/prosiding/jurnal dapat ditandai garis bawah, tebal, atau miring. Pedoman menyebut tahun terbit `disarankan minimal 5 tahun di belakang`: ambigu, bukan batas kedaluwarsa yang tegas. Kriteria sumber internet nonformal juga kurang jelas, sementara tinjauan pustaka melarang sumber yang kebenarannya tidak terjamin [PDF 18 / cetak 17]. Pola normatif menulis `Penulis. Tahun.`, tetapi semua contoh di Lampiran 10 menaruh tahun dalam tanda kurung. Sebagian contoh tidak memuat elemen yang dituntut polanya (misalnya halaman jurnal atau tempat terbit buku daring); jangan salin contoh sebagai templat lengkap tanpa memeriksa jenis sumber dan ketersediaan data bibliografis [PDF 18, 36 / cetak 17, 35].
- Kerangka tujuh jenis sumber: buku `Penulis. Tahun. Judul Buku (edisi). Tempat Terbit: Penerbit.`; buku online tambah `Diakses dari URL... tanggal...`; jurnal/prosiding `Penulis. Tahun. Judul Artikel. Nama Jurnal/Prosiding. Vol. No. Halaman.`; jurnal online/web profesional/resmi tambah URL dan tanggal akses; artikel online `Penulis. Tahun. Judul Artikel. Diakses dari URL... tanggal...`; dokumen situs universitas `Penulis. Tahun. Judul dokumen online. Diakses dari nama Institusi, Judul Web, URL... tanggal...`; publikasi pemerintah `Institusi. Tahun. Judul Publikasi (nomor publikasi). Tempat: Penerbit. Diakses dari URL... tanggal...` [PDF 18-19 / cetak 17-18]. Cocokkan contoh per jenis di Lampiran 10 [PDF 36 / cetak 35].
- Sitasi cukup nama pengarang dan tahun, sesudah kutipan dan sebelum titik akhir kalimat, misalnya `(nama pengarang, tahun)`; jangan jadikan judul sumber sebagai catatan kaki pada halaman [PDF 19 / cetak 18]. Lampiran 9 berisi contoh sitasi naratif `Menurut (Munawar, 2018)` dan parentetik `(Edy, 2016)` serta tiga penulis, bukan izin mengabaikan kecocokan sitasi dengan daftar pustaka [PDF 35 / cetak 34].

## 6. Bahasa dan alat pengetikan [PDF 19 / cetak 18]

- Ketik dengan pengolah teks yang mendukung penulisan akademik terstruktur; LyX/LaTeX direkomendasikan. Rekomendasi bukan larangan Word untuk menyusun draf, tetapi bagian penyerahan punya ketentuan format khusus [PDF 19, 22-23].
- Jangan tulis `dll`, `sbb`, `a.l`; uraikan. Singkatan lain dieja panjang saat pertama muncul diikuti singkatan dalam kurung, setelah itu boleh singkatannya [PDF 19].
- Utamakan padanan Indonesia untuk kata asing. Jika belum terserap, miringkan; pengecualian nama [PDF 11, 19]. Jangan gunakan kata ganti orang `Anda, Kita, Kamu, Saya` dalam tubuh ilmiah; pakai kalimat berita/informasi, bukan perintah. Redaksi formulir pernyataan resmi yang memakai `saya` merupakan konteks berbeda [PDF 19 / cetak 18; PDF 26 / cetak 25].

## 7. Bimbingan, sidang, dan penyerahan

Baca `references/administrasi.md` untuk tugas bimbingan, jadwal, berkas, dan pengumpulan. Untuk memilih alur baca dan kontrak kerja lintas agen, baca `references/agent-playbook.md`. Untuk spesifikasi UML, diagram, caption, dan contoh sumber PlantUML/Mermaid, baca `references/uml-and-diagram-conventions.md`. Untuk standar perancangan visual, larangan gambar AI slop, pemisahan diagram alur kerja vs alur metodologi, navigasi, storyboard, serta evaluasi metrik, baca `references/pedoman-visual-dan-evaluasi.md`. Syarat dari pedoman 2025 perlu dicek ulang pada kanal resmi sebelum dipakai sebagai prosedur terkini.

## Ketidakselarasan yang tidak boleh disembunyikan

Baca `references/ketidakselarasan.md` untuk daftar 18 konflik dan contoh. Jangan putuskan aturan dari satu contoh lampiran; catat dua halaman sumber dan tandai `pedoman ambigu` bila perlu konfirmasi.

## Verifikasi minimum sebelum menyatakan selesai

- Struktur bagian, semua komponen awal, bab 1-4, akhir dan lampiran hadir sesuai relevansi; Daftar Isi serta daftar ilustrasi sesuai halaman sebenarnya.
- Latar belakang paling sedikit tiga alinea dengan fungsi masing-masing; metode dapat direplikasi; minimal dua artikel jurnal/prosiding pendukung; sedikitnya sepuluh sumber total, dengan pasangan sitasi dan pustaka lengkap.
- Format font, kertas, margin, spasi, judul, caption, tabel bersambung, nomor halaman, dan panjang bagian pokok diperiksa pada file sumber dan PDF final. Jangan menebak dari teks ekstraksi saja.
- Abstrak per bahasa, kata kunci dan hitungan kata, hasil asli, halaman dan rentang tahun pustaka diperiksa; tidak ada nama/tanggal/tanda tangan yang direka.
- Untuk sidang/pengumpulan, cek status ACC, buku bimbingan, jurnal, PDF utuh, tenggat, berkas presentasi, berkas terpisah, pengesahan dan stempel, serta instruksi resmi terbaru sebelum mengirim.
- Saat melaporkan kepatuhan, beri status `sesuai / tidak sesuai / belum dapat diuji / pedoman ambigu` pada tiap poin; laporkan konflik dengan kedua halaman, bukan membuat ketentuan baru.

## Rujukan pendamping

- `references/agent-playbook.md`: peta bacaan, hierarki otoritas, kontrak kerja, dan prompt siap pakai untuk semua agen AI.
- `references/empirical-corpus-profile.md`: metode dan angka profil 1.077 PI Informatika 2025-2026 (148 karya inti, 64 teks penuh).
- `references/writing-style-patterns.md`: pola judul, abstrak, Bab I-IV, kalimat, dan cacat umum pada korpus.
- `references/uml-and-diagram-conventions.md`: frekuensi, anatomi, caption, gaya, contoh PlantUML/Mermaid, dan audit UML.
- `references/alur-audit.md`: input audit, pemeriksaan isi dan visual, bukti dan status laporan.
- `references/draf-dokumen.md`: urutan draf lengkap, inden alinea, placeholder kuning, dan cek DOCX/PDF.
- `references/penelitian-terdahulu.md`: contoh tabel perbandingan dan sintesis gap berbasis teks artikel yang diperiksa.
- `references/visual-dan-lampiran-kode.md`: pemilihan visual hitam putih serta lampiran kode lengkap yang diuji.
- `references/administrasi.md`: aturan bimbingan sampai pengumpulan dari pedoman 2025.
- `references/ketidakselarasan.md`: 18 konflik internal pedoman dan contoh lampiran.
- `references/contoh-dan-lampiran.md`: 14 tema/bentuk dan contoh judul, semua Lampiran 1-10 dengan struktur, contoh, dan catatan penerapan.
- `references/cakupan-halaman.md`: indeks cakupan PDF halaman 1-36 terhadap bagian-bagian skill dan konteks pemakaian.
- `references/konflik-visual-lampiran.md`: tata letak contoh, ukuran terukur pada PDF, serta perbedaan contoh dengan ketentuan tertulis. Wajib dibaca untuk sampul, pernyataan, pengesahan, kata pengantar, daftar isi, heading, dan pustaka.
- `references/pedoman-visual-dan-evaluasi.md`: standar perancangan visual, prompt pembuatan diagram AI yang bebas slop, pemisahan diagram sistem vs metodologi, pemodelan UML, navigasi, storyboard, dan batasan masalah.
- PDF pedoman asli: [berkas resmi Prodi Informatika 2025](https://drive.google.com/file/d/1PJt6gNmPIAneWNRWJ77XT3Lz-gTEb07o/view), sumber primer untuk redaksi dan tampilan halaman. Berkas pada tautan resmi telah dicocokkan dengan salinan sumber yang dipakai menyusun skill. PDF tidak didistribusikan ulang dalam repo ini; jangan samakan ringkasan skill dengan naskah asli.
- Untuk revisi pascasidang, cocokkan setiap catatan penguji terhadap naskah dan pedoman. Revisi isi dahulu, lalu nomor subbagian, gambar/tabel, Daftar Isi, abstrak, dan tata letak; jangan menimpa dokumen yang telah diajukan. Validasi DOCX dan PDF akhir secara visual.
