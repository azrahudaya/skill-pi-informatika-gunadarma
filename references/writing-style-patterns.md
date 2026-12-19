# Pola penulisan ilmiah PI Informatika dari korpus 2025-2026

Panduan ini menerjemahkan profil empiris (1.077 metadata, 148 karya inti, 64 teks penuh) menjadi default menulis. Pedoman resmi tetap otoritas pertama. Label: `WAJIB` = pedoman, `POLA` = mayoritas korpus, `SARAN` = praktik baik.

## 1. Judul

Panjang lazim 10-15 kata (median 13). Pola yang dominan:

- `[Verba] [Objek] Menggunakan [Metode/Teknologi] Berbasis [Platform]`
- `Rancang Bangun [Sistem] Berbasis [Teknologi]`
- `Analisis [Aspek] pada [Objek] Menggunakan [Metode]`
- `[Verba] [Objek] untuk [Tujuan]` bila tujuan lebih penting daripada teknologi.

Contoh kerangka, bukan judul siap pakai: `Klasifikasi [objek] Menggunakan [model] Berbasis Web`, `Rancang Bangun Sistem [domain] Berbasis [framework] dan [database]`, `Analisis Sentimen [objek] Menggunakan [algoritma]`.

Data judul: 1.077 judul, 65,8% memakai kata `menggunakan`, 81,5% huruf kapital semua di metadata, pembuka tersering `IMPLEMENTASI`, `PEMBUATAN`, `ANALISIS`, `PENGEMBANGAN`, `RANCANG`, `APLIKASI`, `PERANCANGAN`, `PENERAPAN`, `KLASIFIKASI`. Panjang rata-rata 13,1 kata. Hindari singkatan di judul, kata ulang, dan kalimat tanya (`WAJIB`, PDF 11 / cetak 10).

## 2. Abstrak

Ketentuan pedoman: maksimal 200 kata, satu paragraf, Bahasa Indonesia dan Inggris, memuat masalah, tujuan, metode, hasil, simpulan, kata kunci 3-5 alfabetis (`WAJIB`, PDF 10-11). Fakta korpus: abstrak PDF median 224 kata (70% melampaui 200), abstract Inggris hanya tersedia pada 49% karya, kata kunci rata-rata 4. Ini drift; saat menulis, patuhi 200 kata per bahasa.

Urutan isi yang lazim (median 7,6 kalimat, kalimat pertama 21 kata):

1. Konteks atau masalah (1-2 kalimat, bisa dengan data atau sitasi singkat).
2. Tujuan: `Penelitian ini bertujuan untuk ...` (65% metadata memakai frasa ini).
3. Metode: `Penelitian ini menggunakan metode ...` atau `Metodologi yang digunakan adalah ...`.
4. Hasil: `Hasil pengujian menunjukkan ...`, `Hasil penelitian menunjukkan ...` (21,5% dan 14,5% metadata).
5. Implikasi singkat: `Dengan demikian, ...` atau `Diharapkan dapat ...`.

Kerangka abstrak aplikasi/web (di bawah 200 kata):

> [Masalah singkat satu kalimat]. Penelitian ini bertujuan untuk [verba] [sistem] yang [fungsi]. Sistem dibangun menggunakan [framework/bahasa] dan [database] dengan metode [Waterfall/Prototype]. Fitur meliputi [fitur 1], [fitur 2], dan [fitur 3]. Pengujian dilakukan dengan black box testing dan user acceptance testing terhadap [n] responden. Hasil pengujian menunjukkan [persentase/temuan]. Dengan demikian, [manfaat].

Kerangka abstrak ML/data:

> [Masalah dan data singkat]. Penelitian ini bertujuan untuk [klasifikasi/prediksi] [objek] menggunakan [model]. Dataset [nama, jumlah] dibagi menjadi [split]. Metode [CRISP-DM/pipeline] meliputi [tahap]. Hasil pengujian pada data uji menunjukkan accuracy [nilai], precision [nilai], recall [nilai], dan F1-score [nilai]. Diharapkan model ini dapat [manfaat].

Blok identitas abstrak yang benar (`WAJIB`, contoh Lampiran 4): judul `ABSTRAK`, nama dan NPM, judul PI, `Penulisan Ilmiah. Informatika, Fakultas Teknologi Industri, Universitas Gunadarma, [tahun].`, `Kata Kunci: ...`, `([xii] + [jumlah] + Lampiran)`, isi, `Daftar Pustaka ([tahun awal] - [tahun akhir])`.

Varian yang teramati dan perlu diseragamkan: `ABSTRAK` (131) vs `ABSTRAKSI` (5); `Kata Kunci:` (48), `Kata Kunci :` (33), `Kata kunci:` (32), `Kata kunci :` (24); `Informatika` (96) vs `Jurusan Informatika` (37); `Lampiran` (89) vs `lampiran` (23); 28 karya tidak menulis baris `Penulisan Ilmiah.` dan 23 tidak menulis rentang `Daftar Pustaka (...)`. Pilih satu gaya resmi dan konsisten dua bahasa. Abstract Inggris yang tidak tersedia pada 51% karya adalah temuan audit; jangan dianggap opsional secara pedoman.

Kata kunci: 3-5 frasa benda dari judul dan metode, urut alfabetis, dipisah koma. Contoh `Klasifikasi, CNN, MobileNetV2, Citra, CRISP-DM`. Hindari kata terlalu umum (`Sistem`, `Aplikasi`) kecuali memang inti.

## 3. Bab I Pendahuluan

Median 1.226 kata, 16 paragraf (mean), 5 subbagian. Latar Belakang 1.1 adalah subbagian terpanjang: median 5 paragraf dan 423 kata; 90% karya memakai minimal 3 paragraf dan 78% minimal 4 paragraf. Pedoman mewajibkan minimal 3 alinea untuk Latar Belakang (`WAJIB`, PDF 12).

Urutan alinea 1.1 yang lazim pada 64 teks penuh:

1. Konteks umum atau data masalah (`Perkembangan teknologi informasi ...`, `Kualitas jalan merupakan ...`, `Kucing adalah peliharaan ...`).
2. Teknologi atau konsep yang dipakai (`Salah satu metode yang banyak digunakan adalah ...`).
3. Masalah konkret pada objek atau proses manual yang tidak efisien.
4. Penelitian terdahulu atau celah (`Meskipun demikian, ...`, `Penelitian sebelumnya ...`).
5. Solusi dan pernyataan judul (`Berdasarkan permasalahan tersebut, penelitian ini mengembangkan ...`, `Berdasarkan latar belakang diatas, melalui penulisan ilmiah ini akan dibuat ...`).
6. Opsional: manfaat atau batasan singkat.

Jangan membuka dengan kalimat generik tanpa data (`Di era digital yang serba canggih...`). Korpus memang memakai `Perkembangan teknologi` pada 10% metadata, tetapi tulisan yang dinilai baik menyebut angka, fenomena, atau sumber konkret.

Subbagian lain:

- 1.2 `Batasan Masalah` (63 karya) atau `Ruang Lingkup` (62). Isi lazim berupa daftar bernomor 4-6 butir (data, fitur, platform, pengecualian, batas kuantitatif). Pedoman hanya meminta pembatasan masalah yang diturunkan dari rumusan (`WAJIB` isi, bukan nama). Jangan memakai keduanya sekaligus tanpa alasan.
- 1.3 `Tujuan Penelitian` (100) atau `Tujuan Penulisan` (12). Satu paragraf, kalimat `Tujuan dari penelitian ini adalah ...` atau `Penelitian ini bertujuan untuk ...`. Setiap butir harus dijawab di Bab IV.
- 1.4 `Metode Penelitian` (106) atau `Metodologi Penelitian` (11). Dua alinea lazim: tahapan metode secara kronologis, lalu perangkat keras/lunak (`WAJIB`, PDF 13). Sebut nama metode secara eksplisit: Waterfall, Prototype, CRISP-DM, Luther, MDLC, Extreme Programming, RAD, SDLC, atau metode pengujian lain.
- 1.5 `Sistematika Penulisan` (91) atau `Sistematika Penulisan Ilmiah` (29). Narasi 4 paragraf, satu paragraf per bagian, bukan daftar bernomor (`WAJIB`, PDF 13).

Subbagian memakai Title Case (90% korpus) dan nomor mengikuti induk (`1.1`, `1.2`). Titik sesudah nomor (`1.1.`) muncul pada 32% nomor; pilih satu gaya. Hindari subbagian tunggal (`WAJIB`, PDF 17).

## 4. Bab II Tinjauan Pustaka

Median 3.732 kata, 80 paragraf, sitasi 6,9 per 1.000 kata. Judul bab: `TINJAUAN PUSTAKA` (88) atau `LANDASAN TEORI` (38).

Struktur yang lazim:

1. Teori dasar dari istilah kunci judul, satu subbagian per konsep (misal `2.1 Machine Learning`, `2.2 Deep Learning`, `2.3 Convolutional Neural Network (CNN)`, `2.4 Python`).
2. Teori pendukung alat/framework, ringkas dan fokus pada relevansi, bukan manual penggunaan (`WAJIB`, PDF 13).
3. `Penelitian Terdahulu` atau `State of the Art` pada 54 karya (36,5%). Tabel pembanding + sintesis gap. Pedoman tidak mewajibkan tabel ini; jika dipakai, verifikasi isi dari teks lengkap (`references/penelitian-terdahulu.md`).
4. Tabel simbol/notasi UML atau flowchart pada 45 karya (30,4%) bila bab ini memperkenalkan diagram.
5. Minimal dua artikel jurnal atau prosiding pendukung (`WAJIB`, PDF 13); minimal 10 sumber total (`WAJIB`, PDF 15). Korpus median 25 entri referensi, 62% bergaya APA, DOI 29,6%.

Sitasi: pola `(Nama, Tahun)` atau naratif `Menurut (Nama, Tahun)`. Bab II adalah tempat kepadatan sitasi tertinggi; jangan menaruh klaim teori tanpa sumber. Jangan pakai Wikipedia, Blogspot, atau WordPress (`WAJIB`, PDF 13).

## 5. Bab III Pembahasan per tipe PI

Median 7.347 kata, 152 paragraf, sitasi hampir nol. Judul `PEMBAHASAN` (56) atau `PERANCANGAN DAN IMPLEMENTASI` (54). Struktur bergantung tipe, bukan satu daftar wajib (`WAJIB`, PDF 14).

### Aplikasi web, sistem informasi, mobile

Median 7.105 kata (web). Urutan yang terbaca pada korpus:

1. `Gambaran Umum` atau `Gambaran Umum Sistem`.
2. `Analisis Kebutuhan`: kebutuhan fungsional dan non-fungsional, aktor, tabel kebutuhan.
3. `Perancangan Sistem`: Use Case Diagram, Activity Diagram, Class Diagram, ERD, struktur navigasi, rancangan antarmuka/wireframe.
4. `Implementasi`: potongan kode, hasil tampilan halaman.
5. `Pengujian`: black box testing (100% karya web menyebut) dan UAT (65%); tabel skenario, hasil, kesimpulan pengujian.

Urutan diagram di Bab III lazim: Use Case (per aktor) -> Activity (per proses) -> Class -> ERD -> Struktur Navigasi (per peran) -> Rancangan Halaman -> Hasil Tampilan. Korpus sering memakai 4 level (misal `3.3.2.1.1 Use Case Diagram User`), tetapi pedoman hanya menunjukkan sampai 3 angka; jaga konsistensi.

### Machine learning, data science, NLP, computer vision

Median 8.667 kata (ML). Urutan lazim:

1. `Gambaran Umum` atau `Gambaran Umum Penelitian`.
2. Tahapan CRISP-DM (60% karya ML): `Business Understanding` / `Pemahaman Bisnis`, `Data Understanding` / `Pemahaman Data`, `Data Preparation` / `Persiapan Data`, `Modeling` / `Pemodelan`, `Evaluation` / `Evaluasi`, `Deployment`.
3. Pengumpulan dan prapemrosesan data: sumber, jumlah, split, augmentasi, normalisasi.
4. Arsitektur model, pelatihan, hyperparameter, evaluasi: accuracy (95%), precision/recall (70%), confusion matrix (65%), F1 (60%), k-fold (25%).
5. Implementasi ke aplikasi (web/desktop) dan pengujian black box (65%).
6. Hasil: tabel classification report, confusion matrix, grafik loss/accuracy, contoh prediksi.

### IoT dan sistem tertanam

Median 3.508 kata. Urutan lazim: Gambaran Umum -> Diagram Blok / Analisis Rangkaian -> Flowchart Sistem -> Perangkat Keras dan Lunak -> Analisis Program -> Hasil Uji Coba Alat. Prototype disebut 100% karya IoT. Sertakan tabel pin, sensor, aktuator, dan hasil ukur.

### Game

Median 7.572 kata. Urutan lazim: Gambaran Umum -> Analisis Kebutuhan -> mekanik dan aturan permainan -> diagram (use case/activity/flowchart/navigasi) -> storyboard/aset -> implementasi -> pengujian black box (83%) dan SUS (67%).

### Keamanan dan jaringan

Median 5.321 kata. Urutan lazim: Gambaran Umum -> topologi atau skenario ancaman -> flowchart/metode uji -> implementasi -> hasil. Karya klasifikasi keamanan memakai metrik ML (accuracy 86%, F1 71%). Jangan mengklaim penetrasi tanpa izin atau data uji nyata.

## 6. Bab IV Penutup

Median 366 kata, 5 paragraf. Subbagian `4.1 Kesimpulan` dan `4.2 Saran` (129 karya). Kesimpulan menjawab 1.3 berdasarkan hasil Bab III, bukan mengulang seluruh Bab III (`WAJIB`, PDF 14). Kalimat lazim: `Berdasarkan hasil pengujian ... dapat disimpulkan bahwa ...`. Saran ditujukan ke pihak konkret (pengembang selanjutnya, institusi, pengguna) dan konstruktif; contoh `Untuk pengembangan selanjutnya, disarankan menambahkan ...`.

## 7. Gaya kalimat dan paragraf

- Panjang kalimat rata-rata 21-26 kata. Paragraf 3-6 kalimat; paragraf sangat panjang adalah outlier.
- Gunakan kalimat berita dan bentuk pasif wajar (`Sistem dibangun menggunakan ...`, `Data diolah dengan ...`), bukan kalimat perintah. Korpus memakai kata perintah pada 63% karya (misal `klik menu`, `gunakan ...`); kebiasaan ini tidak boleh dicontoh sebagai gaya ilmiah (`WAJIB`, PDF 19).
- Kata ganti orang dilarang di tubuh ilmiah (`Anda, Kita, Kamu, Saya`). Korpus: `saya` di 28% karya, `anda` 17%, `kita` 11%. Gunakan `penelitian ini`, `sistem`, atau `peneliti` secara hemat.
- `peneliti` muncul di 73% karya dan `penulis` di 53%; keduanya bukan kata ganti orang, tetapi pengulangan berlebihan membuat prosa kaku. Default: subjek `sistem`, `model`, `aplikasi`, atau `penelitian ini`.
- Istilah asing yang belum terserap dimiringkan; singkatan dieja panjang saat pertama muncul (`WAJIB`, PDF 19). Jangan menulis `dll`, `dsb`, `sbb`, `a.l`; hanya 3 dari 64 karya teks penuh memakainya.
- Sitasi ditempatkan sebelum titik akhir kalimat: `... (Nama, 2025).` atau naratif `Menurut (Nama, 2025), ...`.
- Hindari kalimat pembuka generik tanpa data dan kalimat penutup kosong (`Dengan demikian dapat disimpulkan bahwa sistem ini sangat bermanfaat`). Ganti dengan angka atau fakta hasil.

## 8. Cacat yang paling sering ditemukan

1. Abstrak lebih dari 200 kata (70% karya inti) dan abstract Inggris tidak ada (51%). Perbaiki: potong ke 200, sediakan dua bahasa.
2. Spasi nomor caption (`Gambar 3. 1`, `Tabel 3. 1`) pada 32% caption. Perbaiki menjadi `Gambar 3.1`.
3. Label kata kunci dan baris institusi tidak konsisten antar halaman. Samakan `Kata Kunci:` dan `Informatika`.
4. Kata kunci di luar 3-5 (13,5%) atau tidak alfabetis. Perbaiki.
5. Daftar pustaka di bawah 10 entri (10,1% karya), DOI hanya 30%, gaya campur APA dan FTI. Perbaiki jumlah, format, dan DOI.
6. Penomoran bab campur (`BAB I` lalu `1.2`) atau subbagian level 4 tanpa konsistensi. Samakan seluruh naskah dan Daftar Isi.
7. Caption tabel/gambar tidak sinkron dengan Daftar Gambar/Tabel atau tidak dirujuk di teks (`WAJIB`, PDF 17-18).
8. Kode program ditempel sebagai gambar biasa (69 caption). Pedoman menempatkan listing di Lampiran 8 pt; bila kode tampil di Bab III, gunakan blok teks, bukan tangkapan layar.
9. Istilah teknis diterjemahkan tidak konsisten (misal `pelatihan` vs `training`, `kelas` vs `class`). Pilih satu dan konsisten, istilah asing miring.
10. Judul bab salah ketik (`TINJUAN PUSTAKA`, `ORIGINALITAS`, `PEMBUATAN` yang tidak konsisten dengan sampul). Periksa ulang.

## 9. Default cepat saat menulis

- Bab I: 5 subbagian, 1.1 minimal 4 paragraf (pedoman minimal 3), total sekitar 1.000-1.400 kata.
- Bab II: teori per istilah judul, minimal 2 artikel jurnal/prosiding, sitasi 6-8 per 1.000 kata, sekitar 3.500-4.500 kata.
- Bab III: mengikuti urutan tipe PI, sekitar 7.000-8.500 kata untuk web/ML, 3.500 kata untuk IoT, tabel pengujian, diagram sesuai spesifikasi UML.
- Bab IV: 2 subbagian, sekitar 350-450 kata, 3-6 paragraf.
- Referensi: target 20-30 entri (median 25), mayoritas jurnal 5-10 tahun terakhir, DOI dilengkapi, gaya FTI.
- Abstrak: tepat 200 kata atau kurang, dua bahasa, kata kunci 4 (rentang 3-5), alfabetis.
