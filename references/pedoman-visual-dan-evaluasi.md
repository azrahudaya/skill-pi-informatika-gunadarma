# Standar visual, diagram, dan evaluasi PI Informatika

Gunakan panduan ini saat membuat atau mengaudit ilustrasi sistem, diagram, grafik hasil, dan skema metodologi. Sumber aturan: pedoman 2025 (caption dan penomoran, PDF 17-18) dan profil empiris korpus (`empirical-corpus-profile.md`). Label `WAJIB`, `SARAN`, dan `POLA` dipakai secara eksplisit.

## 1. Prinsip umum

- Visual hanya dipakai bila membantu pembaca memeriksa angka, alur, atau perbandingan. Pedoman tidak mewajibkan jumlah gambar minimum dan tidak melarang bagian tanpa gambar.
- Default warna: hitam putih atau abu-abu kontras tinggi, latar putih, tanpa gradien, bayangan, 3D, atau dekorasi. Korpus menunjukkan mayoritas diagram monokrom, dengan sebagian kecil header swimlane atau elips berwarna.
- Setiap gambar dan tabel dirujuk nomornya di teks (`Gambar 3.1`, `Tabel 3.1`) dan caption sinkron dengan Daftar Gambar/Tabel (`WAJIB`, PDF 17-18).
- Jangan menyalin gambar dari sumber lain tanpa atribusi `(Sumber: Penulis, Tahun)` di caption dan entri daftar pustaka.

## 2. Standar generate diagram dengan AI atau tool kode

1. Jangan memakai generator gambar difusi untuk diagram teknis (use case, activity, class, ERD, flowchart, arsitektur). Gunakan PlantUML, Mermaid, draw.io, atau alat vektor. Generator gambar AI berisiko menghasilkan teks gibberish dan simbol yang salah.
2. Bila tetap memakai prompt gambar AI untuk ilustrasi nonteknis, batasi: `clean academic technical diagram, flat design, white background, high-contrast monochrome, crisp legible typography, Indonesian labels`. Periksa ulang semua teks secara visual.
3. Ekspor PNG minimal 2400 piksel sisi panjang atau 300 DPI, atau SVG. Latar putih `#FFFFFF`, bukan transparan.
4. Keterbacaan fotokopi: garis minimal 1-1.5 pt, label minimal 10 pt pada ukuran cetak, font sans-serif untuk diagram, tanpa garis super tipis atau abu-abu pucat.
5. Anatomi, jumlah elemen, caption, dan sumber kode per jenis diagram diatur di `uml-and-diagram-conventions.md`.

## 3. Katalog diagram menurut tipe PI

- Web, sistem informasi, mobile: Use Case, Activity, Class, ERD, Struktur Navigasi, rancangan halaman, tangkapan layar implementasi.
- Machine learning: flowchart tahapan/CRISP-DM, diagram arsitektur model, grafik loss/accuracy, confusion matrix, classification report, Grad-CAM atau visual hasil lain.
- IoT: diagram blok, skema rangkaian, flowchart alat, tabel pin/sensor, foto atau tangkapan hasil uji.
- Game: use case/activity atau flowchart, struktur navigasi, storyboard, tangkapan layar.
- Keamanan: topologi jaringan, flowchart skenario, diagram alur serangan/pertahanan, tabel hasil uji.

Pemisahan penting: **diagram metodologi penelitian** (tahapan peneliti dari identifikasi masalah sampai kesimpulan) berbeda dari **diagram alur sistem** (alur data dan logika aplikasi). Untuk CRISP-DM, diagram metodologi menampilkan fase Business Understanding sampai Deployment; untuk aplikasi web, Activity Diagram menampilkan aksi pengguna dan respons sistem per proses. Jangan mencampur keduanya dalam satu gambar.

Contoh struktur diagram metodologi yang lazim pada korpus: `Mulai -> Pengumpulan data -> Pra-pemrosesan -> Pelatihan model -> Evaluasi -> [valid?] -> Implementasi -> Selesai`, dengan cabang kembali ke pelatihan bila model belum memenuhi target. Untuk Waterfall: `Analisis kebutuhan -> Desain -> Implementasi -> Pengujian -> Pemeliharaan` linier. Untuk Prototype: siklus `Analisis -> Rancang -> Bangun -> Evaluasi` yang berulang.

## 4. Struktur isi yang didukung data korpus

Butir berikut adalah `SARAN` atau `POLA`, bukan kutipan pedoman, kecuali disebut `WAJIB`.

1. Subbab 1.1 Latar Belakang: median 5 paragraf dan 423 kata pada 64 teks penuh. Pedoman mewajibkan minimal 3 alinea (`WAJIB`, PDF 12). Pola yang kuat: konteks/masalah, teknologi, masalah konkret, celah penelitian, solusi dan judul.
2. Subbab 1.2: `Batasan Masalah` dan `Ruang Lingkup` sama sering (63 dan 62 karya). Isi batas konkret: data, fitur, platform, pengecualian, batas kuantitatif bila relevan. Jangan memaksakan nama salah satu judul bila pembimbing memakai yang lain.
3. Subbab 1.4 Metode Penelitian: dua alinea lazim, tahapan kronologis dan perangkat keras/lunak (`WAJIB` isi, PDF 13). Sebut metode secara eksplisit dan urutan tahapnya.
4. Bab II: definisikan istilah kunci judul; minimal dua artikel jurnal/prosiding (`WAJIB`, PDF 13). Tabel penelitian terdahulu ditemukan di 36,5% karya inti, bukan kewajiban.
5. Bab III: urutan mengikuti tipe PI. Web: Analisis Kebutuhan -> Perancangan (UML, navigasi, UI) -> Implementasi -> Pengujian. ML: CRISP-DM dan evaluasi metrik. IoT: blok/rangkaian/flowchart -> program -> uji coba alat. Kode program ditulis sebagai teks monospasi 8 pt di Lampiran (`WAJIB` format lampiran, PDF 16); menempel kode sebagai gambar di Bab III adalah `POLA` yang perlu dikoreksi.

## 5. Grafik hasil evaluasi

1. Diagram batang: sumbu Y mulai dari nol; beri nilai di atas batang atau sumbu yang jelas; pembedaan seri memakai arsiran, pola garis, atau penanda bentuk, bukan palet warna pelangi.
2. Histogram/distribusi: tampilkan sumbu dan rentang; garis mean/median bila relevan.
3. Grafik training/validation: satu sumbu untuk accuracy/loss, label epoch, legenda singkat, sumbu mulai dari nilai yang wajar (boleh bukan nol untuk loss).
4. Confusion matrix: label kelas lengkap, angka di setiap sel, diagonal diberi penekanan teks atau arsiran; hindari colormap pelangi, pakai skala abu-abu atau satu warna netral.
5. Grafik evaluasi kualitatif (Grad-CAM, word cloud, contoh prediksi): sertakan keterangan kelas dan alasan pemilihan contoh; jangan memakai gambar generatif.

## 6. Ringkasan metode dan metrik yang lazim

Berdasarkan 64 teks penuh:

- Web: black box testing 100%, Waterfall 75%, UAT 65%, Prototype 55%. Metrik fungsional: jumlah skenario lulus/gagal, persentase kelulusan, skor UAT/SUS bila ada.
- ML: CRISP-DM 60%, accuracy 95%, precision/recall 70%, confusion matrix 65%, F1 60%, k-fold 25%. Laporkan split data, jumlah sampel, metrik di data uji, dan tabel per kelas.
- IoT: Prototype 100%, pengujian alat 60%. Laporkan kondisi uji (jarak, waktu, sensor), jumlah percobaan, keberhasilan.
- Game: black box 83%, SUS 67%.
- Keamanan: metrik klasifikasi (accuracy 86%, F1 71%) atau tabel skenario/kerentanan.

Jangan mengklaim suatu metode dipakai hanya karena istilahnya muncul sekali. Pilih metode yang benar-benar dijalankan dan jelaskan tahapannya. Jangan mengarang angka evaluasi; tandai `belum diuji` bila data belum ada.

## 7. Verifikasi visual minimum

1. Periksa PDF final, bukan hanya teks: caption tabel di atas, caption gambar di bawah, keduanya di tengah; nomor tanpa spasi (`Gambar 3.1`).
2. Rujukan nomor gambar/tabel ada di paragraf sebelumnya atau di sekitarnya.
3. Semua item di Daftar Gambar dan Daftar Tabel cocok nomor, judul, dan halaman.
4. Grafik terbaca saat dicetak hitam putih; teks tidak terpotong; legenda tidak menutupi data.
5. Diagram UML mengikuti `uml-and-diagram-conventions.md`: label konsisten, tidak ada node buntu, caption benar, tidak ada gambar buram atau tangkapan kanvas editor.
6. Laporkan status `sesuai`, `tidak sesuai`, `belum dapat diuji`, atau `pedoman ambigu` per butir, dengan bukti halaman atau bagian.
