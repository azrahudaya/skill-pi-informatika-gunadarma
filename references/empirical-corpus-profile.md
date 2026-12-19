# Profil empiris korpus PI Informatika Gunadarma 2025-2026

Dokumen ini merangkum hasil pengambilan dan analisis Penulisan Ilmiah (PI) Prodi Informatika S1 Gunadarma dari repositori perpustakaan digital (GDLib). Angka di sini adalah **pola empiris**, bukan pengganti pedoman resmi 2025. Status setiap butir: `WAJIB` bila ada di pedoman, `POLA` bila berasal dari mayoritas korpus, `SARAN` bila praktik baik yang disimpulkan.

## 1. Metode dan cakupan data

Pengambilan dilakukan pada 19 Desember 2026 memakai klien GDLib yang sama dengan skill `gunadarma-library` (`library.gunadarma.ac.id/repository`, filter `jurusan=6` Informatika S1, `jenis=ssm`, tahun indeks 2026 dan 2025).

| Lapisan | Jumlah | Isi |
| --- | ---: | --- |
| Rekaman metadata GDLib | 1.077 | 228 pada filter tahun 2026 dan 849 pada filter tahun 2025; judul dan abstrak metadata |
| Karya unduhan inti | 148 | Abstrak Indonesia, Daftar Isi, Daftar Tabel, Daftar Gambar, Daftar Pustaka |
| Karya teks penuh | 64 | Bab I sampai Bab IV dari 58 karya sampel berstrata dan 6 karya uji tambahan (2 karya uji sudah ada di sampel) |
| Karya tambahan diagram | 25 | Bab III karya ber-UML di luar sampel teks penuh |
| Total caption diagram UML | 567 | Use Case, Activity, Class, ERD, Sequence, Deployment dari 56 karya; 516 halaman unik |
| Total halaman diagram desain dirender | 1.097 | Termasuk flowchart, navigasi, wireframe, arsitektur; 75 karya |
| Lembar kontak diperiksa visual | 8 lembar | 72 halaman diagram dari 56 karya UML dan karya desain |

Catatan tahun: filter tahun GDLib bukan tahun sampul. Pada 1.077 rekaman, 905 karya menyebut tahun 2026 di halaman sampul dan 172 menyebut 2025, walaupun filter indeks terbagi 228 dan 849. Karena itu semua angka korpus dilaporkan sebagai karya terindeks 2025-2026, bukan tahun terbit tunggal.

Batas teknis: unduhan inti diambil berurutan dari hasil terbaru (228 karya filter 2026 lebih dahulu, lalu sebagian filter 2025), bukan sampel acak penuh. Sampel teks penuh dipilih berstrata menurut tema dari 148 karya inti. Penghitungan caption dan referensi memakai parser teks PDF; angka ekstrem (misalnya 158 entri referensi) bisa memuat kesalahan parsing, sehingga median lebih layak dikutip daripada mean.

## 2. Komposisi tema dan judul

Komposisi tema dari 1.077 metadata (klasifikasi kata kunci judul, bukan label resmi prodi):

| Tema | Jumlah | Persen |
| --- | ---: | ---: |
| Machine learning, AI, data mining | 346 | 32% |
| Aplikasi web, sistem informasi | 308 | 29% |
| Keamanan, jaringan | 106 | 10% |
| Game | 101 | 9% |
| Mobile, Android | 75 | 7% |
| IoT, mikrokontroler | 74 | 7% |
| Analisis data, dashboard | 32 | 3% |
| Lain-lain | 35 | 3% |

Pada 148 karya inti: ML 56 (38%), web 44 (30%), game 15 (10%), keamanan 13 (9%), IoT 9 (6%), mobile 9 (6%), lain-lain 2.

Judul (n=1.077): rata-rata 13,1 kata, median 13, maksimum 26. Sebanyak 878 judul (81,5%) berhuruf kapital semua di metadata GDLib. Pembuka tersering: `IMPLEMENTASI` 161, `PEMBUATAN` 145, `ANALISIS` 96, `PENGEMBANGAN` 92, `RANCANG` 86, `APLIKASI` 83, `PERANCANGAN` 80, `PENERAPAN` 48, `KLASIFIKASI` 46, `SISTEM` 44.

Frasa judul: `menggunakan` 709 (65,8%), `berbasis web` 225, `berbasis website` 90, `berbasis android` 48, `rancang bangun` 85, `analisis` 124, `visualisasi` 31, `chatbot` 41, `rekomendasi` 49. Teknologi yang disebut di judul: PHP 67, CNN 63, MySQL 60, Android 59, mobile 51, Random Forest 50, Unity 45, YOLOv 41, Streamlit 40, Laravel 38, Naive Bayes 30, BERT 25, ESP32 22, Arduino 21, LSTM 19, Godot 18, React 18, Flutter 17, Gemini 16, XGBoost 14, ESP8266 13, Kotlin 13, CodeIgniter 12, OpenCV 11.

## 3. Panjang dan proporsi naskah

Halaman: bagian awal (angka Romawi) median 13 halaman (n=114; xii 29, xiv 22, xiii 19, xv 14). Bagian pokok median 79,5 halaman, mean 93, kisaran interkuartil 64-102, persentil 90 = 157, minimum 25, maksimum 290.

| Bagian | Median kata | Mean kata | Mean paragraf | Rata-rata kata per kalimat | Sitasi per 1.000 kata |
| --- | ---: | ---: | ---: | ---: | ---: |
| Bab I | 1.226 | 1.272 | 16,4 | 23,1 | 2,9 |
| Bab II | 3.732 | 4.992 | 80,5 | 22,8 | 6,9 |
| Bab III | 7.347 | 8.151 | 152,1 | 21,3 | 0,2 |
| Bab IV | 366 | 431 | 5,0 | 25,7 | 0,01 |

Angka mean Bab II tertarik outlier 22.427 kata; median lebih representatif. Sitasi hampir seluruhnya berada di Bab I dan Bab II. Bab III hampir tanpa sitasi.

## 4. Struktur bab dan penamaan subbagian

Gaya penomoran bab dari 127 entri bab yang terbaca (148 Daftar Isi):

| Gaya | Jumlah karya | Persen |
| --- | ---: | ---: |
| `1. PENDAHULUAN` (angka dengan titik) | 81 | 64% |
| `BAB I PENDAHULUAN` (Romawi) | 18 | 14% |
| `BAB 1 PENDAHULUAN` (angka) | 15 | 12% |
| `1 PENDAHULUAN` (tanpa titik) | 6 | 5% |
| tanpa nomor | 7 | 6% |

Penomoran Romawi pada Bab IV juga muncul satu kali (`IV. PENUTUP`). Pedoman memakai angka Arab; gaya `1.` dan `BAB 1` sejalan, `BAB I` adalah variasi yang lazim tetapi bukan contoh pedoman.

Judul bab yang terbaca:

| Posisi | Judul | Jumlah |
| --- | --- | ---: |
| Bab II | TINJAUAN PUSTAKA | 88 |
| Bab II | LANDASAN TEORI | 38 |
| Bab II | TINJUAN PUSTAKA (salah ketik) | 1 |
| Bab III | PEMBAHASAN | 56 |
| Bab III | PERANCANGAN DAN IMPLEMENTASI | 54 |
| Bab III | ANALISIS DAN PEMBAHASAN | 4 |
| Bab III | METODE PENELITIAN | 3 |
| Bab IV | PENUTUP | 121 |
| Bab IV | KESIMPULAN DAN SARAN | 4 |

Nama subbagian Bab I pada 148 karya:

| Nomor | Varian utama | Jumlah |
| --- | --- | ---: |
| 1.1 | Latar Belakang | 127 + 3 Latar Belakang Masalah |
| 1.2 | Batasan Masalah | 63 |
| 1.2 | Ruang Lingkup | 62 |
| 1.2 | Rumusan Masalah | 5 |
| 1.3 | Tujuan Penelitian | 100 |
| 1.3 | Tujuan Penulisan / Tujuan | 12 / 10 |
| 1.4 | Metode Penelitian | 106 |
| 1.4 | Metodologi Penelitian | 11 |
| 1.5 | Sistematika Penulisan | 91 |
| 1.5 | Sistematika Penulisan Ilmiah | 29 |

Casing subbagian: dari 3.768 entri level 2, 3.392 (90%) Title Case, 274 (7%) HURUF KAPITAL, 102 (3%) sentence case. Level 3: 4.209 Title Case (91%), 200 UPPER, 219 sentence. Jadi Title Case adalah default kuat, bukan HURUF KAPITAL.

Subbagian level 4 (`3.3.2.1.1`) muncul pada 26 dari 149 karya (17%), total 610 entri. Pedoman hanya menunjukkan hierarki sampai tiga angka; bila memakai level 4, konsistenkan penomoran dan daftar isi. Sebanyak 2.706 dari 8.433 nomor subbagian (32%) ditulis dengan titik sesudah nomor (`1.1. Latar Belakang`), sisanya tanpa titik (`1.1 Latar Belakang`).

Subbagian yang sering muncul di Bab III (jumlah karya yang punya entri itu): Struktur Navigasi 88, Use Case Diagram 85, Activity Diagram 76, Penelitian Terdahulu 56, Class Diagram 47, Black Box Testing 44 + Blackbox Testing 20, Flowchart 41, Perancangan Sistem 35, Analisis Kebutuhan 32, Gambaran Umum 31, UML 29, User Acceptance Testing (UAT) 27, Data Preparation 27, Data Understanding 26, Deployment 26, Kebutuhan Fungsional 26, Evaluation 25, Perancangan Basis Data 19, Entity Relationship Diagram 17, Skala Likert 13, Sequence Diagram 13.

## 5. Abstrak dan kata kunci

| Aspek | Indonesia (n=148) | Inggris (n=72) |
| --- | ---: | ---: |
| Median kata | 224 | 203 |
| Mean kata | 210,3 | 196,4 |
| Maksimum | 369 | 320 |
| Lebih dari 200 kata | 104 (70%) | 37 (51%) |
| Rata-rata kata kunci | 4,0 | 4,1 |
| Kata kunci di luar 3-5 | 20 (13,5%) | 8 |

Hanya 72 dari 148 karya (49%) menyertakan abstract Inggris sebagai berkas terpisah atau halaman sendiri. Pada 28 karya, abstrak Indonesia tidak memuat baris `Penulisan Ilmiah.`; pada 23 karya tidak ada baris `Daftar Pustaka (tahun - tahun)`.

Varian format yang teramati:

| Unsur | Varian dan jumlah |
| --- | --- |
| Judul halaman | `ABSTRAK` 131, `ABSTRAKSI` 5, `ABSTRACT` pada berkas Indonesia 1, tidak terbaca 11 |
| Label kata kunci | `Kata Kunci:` 48, `Kata Kunci :` 33, `Kata kunci:` 32, `Kata kunci :` 24, tidak ada 11 |
| Baris institusi | `Informatika` 96, `Jurusan Informatika` 37, lain 15 |
| Penulisan lampiran | `Lampiran` 89, `lampiran` 23, lain 2 |
| Abstrak Inggris | `KEYWORDS:` 52, `Keywords :` 13, `ABSTRACK` 3 salah ketik |

Abstrak di metadata GDLib (1.077 rekaman) berbeda dari abstrak PDF formal: median hanya 161 kata, 163 rekaman (15%) di atas 200 kata, dan 77 (7%) di bawah 100 kata. Metadata pencarian sering berupa versi pendek. Jangan menyalin abstrak metadata sebagai abstrak naskah.

Pola kalimat abstrak metadata (n=1.077): 702 (65,2%) memuat `penelitian ini bertujuan`, 558 menyebut `bertujuan untuk`, 232 (21,5%) `hasil pengujian menunjukkan`, 156 (14,5%) `hasil penelitian menunjukkan`, 102 (9,5%) `dengan demikian`, 126 (11,7%) `diharapkan dapat`. Rata-rata 7,6 kalimat, kalimat pertama rata-rata 21 kata.

## 6. Daftar pustaka dan sitasi

Dari 148 karya: 4.715 entri referensi. Median 25 entri per karya, mean 31,9, maksimum 158. Sebanyak 15 karya (10,1%) kurang dari 10 entri. DOI muncul pada 29,6% entri, URL pada 52,1%, `n.d.` pada 0,5%. Median tahun per karya 2024; 92,6% karya punya median tahun referensi 2020 atau lebih baru; rentang tahun median 9 tahun (termasuk sumber lama untuk teori dasar).

Gaya entri: 2.912 (61,8%) memakai pola APA dengan tahun dalam kurung, misalnya `Nama, A. (2025). Judul. Nama Jurnal, 3(2), 103-111. https://doi.org/...`. Hanya 283 entri (6,0%) mendekati pola FTI `Penulis. Tahun. Judul.`. Pedoman meminta format FTI, jadi pola APA adalah `POLA` dominan, bukan aturan.

Kepadatan sitasi teks penuh: Bab I 2,9 per 1.000 kata, Bab II 6,9 per 1.000 kata, Bab III 0,2 per 1.000 kata, Bab IV 0,01. Sitasi Bab II sekitar 2,4 kali Bab I.

## 7. Gambar, tabel, dan caption

Median 28 gambar per karya (mean 36, maksimum 184) dan median 9 tabel (mean 11,8, maksimum 66). Daftar Gambar tersedia pada 145/148 karya (98%), Daftar Tabel pada 142/148 (96%). Sebaran nomor: 82% gambar dan tabel berada di Bab III, 17-18% di Bab II, sisanya di Bab I dan IV.

Tipe caption gambar yang terbaca dari 5.224 entri Daftar Gambar: screenshot/tampilan 1.264, wireframe/mockup 359, activity 343, navigation 229, grafik/chart 188, flowchart 109, use case 106, arsitektur 87, class 70, listing/kode 69, symbol 38, methodology 33, sequence 28, deployment 26, ERD 25, storyboard 11, DFD 2, komponen 1, state 1, sisanya 2.233 caption lain (dataset, hasil pengujian, diagram blok, tampilan output). Kode program sebagai Gambar adalah `POLA` yang muncul (69 caption), tetapi pedoman menempatkan listing di Lampiran.

Casing caption: 4.944 (94,6%) Title Case, 154 (2,9%) HURUF KAPITAL, 125 (2,4%) sentence case.

Cacat spasi nomor caption: 1.660 dari 5.224 caption gambar (31,8%) menulis `Gambar 3. 1` (spasi setelah titik), dan 532 dari 1.739 caption tabel (30,6%) menulis `Tabel 3. 1`. Ini `POLA` salah, bukan format yang ditiru. Nomor tanpa spasi (`Gambar 3.1`) adalah format yang benar.

Tabel yang lazim: penelitian terdahulu/state of the art pada 54 karya (36,5%), tabel simbol/notasi (Activity, Use Case, Class, Flowchart) pada 45 karya (30,4%), tabel spesifikasi perangkat keras/lunak pada 31 karya (21%), tabel pengujian/black box pada 79 karya (53%). Caption tabel tersering: `Penelitian Terdahulu` 31, `Simbol Activity Diagram` 13, `Simbol Use Case Diagram` 12, `Kebutuhan Perangkat Keras` 8, `Kebutuhan Perangkat Lunak` 8, `Use Case Diagram` 8, `Hasil Pengujian Black Box` 8.

## 8. UML dan diagram

Dari 148 karya inti, 68 (46%) memiliki sedikitnya satu diagram UML di Bab III. Sebaran menurut tema:

| Tema | Karya dengan UML | Persentase tema |
| --- | ---: | ---: |
| Web/sistem informasi | 32 dari 44 | 73% |
| Mobile | 6 dari 9 | 67% |
| Game | 5 dari 15 | 33% |
| Machine learning | 18 dari 56 | 32% |
| Keamanan | 4 dari 13 | 31% |
| IoT | 2 dari 9 | 22% |

Jenis dan jumlah pada Bab III (hanya caption Bab 3, bukan tabel simbol):

| Diagram | Karya | Jumlah gambar | Rata-rata per karya | Caption diawali jenis diagram |
| --- | ---: | ---: | ---: | ---: |
| Use Case Diagram | 62 | 100 | 1,6 | 75 dari 100 |
| Activity Diagram | 53 | 333 | 6,3 | 298 dari 333 |
| Class Diagram | 29 | 29 | 1,0 | 27 dari 29 |
| Entity Relationship Diagram | 20 | 20 | 1,0 | 17 dari 20 |
| Deployment Diagram | 16 | 25 | 1,6 | sebagian nama deployment |
| Sequence Diagram | 9 | 22 | 2,4 | 20 dari 22 |

Activity Diagram adalah diagram terbanyak (333 gambar, rata-rata 6,3 per karya yang memakainya), disusul Use Case (100) dan Class (29). ERD biasanya satu diagram per sistem. Contoh caption yang sangat sering: `Use Case Diagram Admin` (15), `Class Diagram` (15), `Use Case Diagram` (12), `Use Case Diagram User` (10), `Activity Diagram` (6), `Activity Diagram Login` (6), `Activity Diagram Admin` (6), `Activity Diagram Login Admin` (5), `Activity Diagram Logout` (5), `Entity Relationship Diagram (ERD)` (4). Varian `Diagram Use Case` ada tetapi minoritas.

## 9. Metode dan evaluasi pada 64 karya teks penuh

Persentase karya yang menyebut istilah (boleh lebih dari satu karena banyak karya menyebut tahapan sekaligus):

| Metode/pengujian | Web (n=20) | ML (n=20) | Game (n=6) | IoT (n=5) | Keamanan (n=7) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Black box | 100% | 65% | 83% | 60% | 43% |
| Waterfall | 75% | 15% | 33% | 0% | 14% |
| Prototype | 55% | 35% | 33% | 100% | 14% |
| SDLC disebut | 50% | 10% | 33% | 20% | 14% |
| CRISP-DM | 0% | 60% | 0% | 0% | 43% |
| UAT | 65% | 10% | 33% | 0% | 0% |
| SUS | 10% | 10% | 67% | 0% | 0% |
| Accuracy/akurasi | 50% | 95% | 67% | 80% | 86% |
| Precision/recall | 35% | 70% | 67% | 80% | 86% |
| F1-score | 5% | 60% | 0% | 0% | 71% |
| Confusion matrix | 5% | 65% | 0% | 0% | 71% |
| K-fold/cross validation | 0% | 25% | 0% | 0% | 0% |

Pola utama: web memakai Waterfall atau Prototype dengan Black Box dan UAT; ML memakai CRISP-DM dengan accuracy, precision/recall, F1, confusion matrix; IoT memakai Prototype dan pengujian alat; game memakai Black Box dan SUS. Karya keamanan yang berupa klasifikasi (phishing, malware) memakai metrik ML.

Latar Belakang (1.1): median 5 paragraf dan 423 kata (mean 5,6 paragraf dan 480 kata; n=63). Sebanyak 57 dari 63 karya (90%) memakai 3 paragraf atau lebih dan 49 karya (78%) memakai 4 atau lebih; 6 karya hanya 2 paragraf. Sebaran paragraf: 2 (6 karya), 3 (8), 4 (14), 5 (7), 6 (7), 7 (10), 8 (4), 10-12 (6), 17 (1). Median per tema: ML 6, web 4, game 4, IoT 5, mobile 7.

Penanda gaya pada 64 teks penuh: `peneliti` muncul di 47 karya (73%), `penulis` di 34 (53%), `saya` di 18 (28%), `anda` di 11 (17%), `kita` di 7 (11%), `kami` di 4. Singkatan `dll/dsb/sbb` hanya di 3 karya. Kalimat perintah (lakukan, gunakan, klik, pastikan) muncul di 40 karya (63%). Pedoman melarang kata ganti `Anda, Kita, Kamu, Saya`; 28% memakai `saya` adalah drift yang tidak boleh dicontoh.

## 10. Tipografi terukur pada PDF

Dari 128 berkas bab pada 64 karya: ukuran huruf dominan 12 pt pada 116 berkas (91%), 11-11,5 pt pada 11 berkas. Times New Roman dipakai pada semua sampel (varian regular, bold, italic). Jarak baris median 20,7 pt untuk huruf 12 pt, setara spasi 1,5 di Word (rasio 1,72 terhadap ukuran font).

| Ukuran | Nilai terukur |
| --- | --- |
| Margin kiri mode | 113 pt = 3,99 cm pada 75/128 berkas; 114 pt pada 12 berkas |
| Margin kanan median | 82 pt = 2,89 cm |
| Inden baris pertama | 36 pt = 1,27 cm (mode x0 113 lalu 149 pt) pada 47 karya |
| Ukuran body | 12 pt pada 91% berkas |
| Jarak baris | 20,7 pt, setara 1,5 spasi |

Margin kiri 4 cm dan kanan 3 cm sesuai pedoman; variasi margin kiri lebih besar (5,3 cm) muncul pada sebagian kecil berkas. Inden 1,27 cm adalah `POLA` draf mahasiswa, bukan angka pedoman.

## 11. Cara memakai angka ini

- Pakai median/statistik sebagai **default** saat menulis, misalnya jumlah kata bab, jumlah diagram, gaya caption, atau pemilihan metode menurut tema.
- Jangan melanggar `WAJIB` hanya karena mayoritas korpus melakukan hal lain. Contoh: abstrak PDF median 224 kata dan 70% melampaui 200 kata, tetapi pedoman tetap menetapkan maksimum 200 kata per abstrak. Saat menulis, patuhi 200; saat mengaudit, tandai pelanggaran.
- Jangan mengutip angka korpus tanpa menyebut ukuran sampelnya. Tulis `pada 148 karya inti` atau `pada 64 teks penuh`, bukan `semua mahasiswa`.
- Untuk audit format, cacat yang paling sering muncul adalah spasi nomor caption (`Gambar 3. 1`, 32%), abstrak lebih dari 200 kata (70%), abstract Inggris tidak tersedia (51%), label kata kunci dan baris institusi tidak konsisten, referensi tanpa DOI (70% entri), dan subbagian level 4 (17% karya).
