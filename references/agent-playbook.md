# Playbook agen untuk skill PI Informatika Gunadarma

Panduan ini menjelaskan cara agen AI memakai paket skill ini secara konsisten, apa pun agennya. Semua isi skill berupa Markdown biasa dan skrip Python standar, tanpa API khusus vendor, tanpa MCP, dan tanpa ketergantungan tool tertentu.

## Peta berkas

- `SKILL.md`: aturan inti, ruang lingkup, alur kerja, dan rute ke referensi.
- `references/empirical-corpus-profile.md`: metode dan angka profil 1.077 PI Informatika 2025-2026, 148 diunduh inti, puluhan teks penuh.
- `references/writing-style-patterns.md`: pola judul, abstrak, Bab 1-4, dan kalimat yang lazim pada korpus.
- `references/uml-and-diagram-conventions.md`: kapan diagram dipakai, urutan, anatomi, caption, dan spesifikasi generate UML.
- `references/visual-dan-lampiran-kode.md`: aturan caption, tabel, grafik, dan lampiran kode.
- `references/pedoman-visual-dan-evaluasi.md`: standar perancangan visual dan evaluasi.
- `references/penelitian-terdahulu.md`: tabel perbandingan dan sintesis gap.
- `references/draf-dokumen.md` dan `references/alur-audit.md`: membuat draf dan audit.
- `references/administrasi.md` dan `references/ketidakselarasan.md`: administrasi serta konflik pedoman.
- `references/contoh-dan-lampiran.md`, `references/cakupan-halaman.md`, `references/konflik-visual-lampiran.md`: indeks pedoman 2025.
- `scripts/validate.py`: cek kelengkapan paket, bukan penjamin mutu naskah.

## Urutan keputusan

1. Tentukan tugas: draf baru, audit, generate diagram/UML, penelitian terdahulu, atau administrasi sidang.
2. Baca `SKILL.md` sampai bagian yang relevan. Jangan memuat seluruh referensi sekaligus bila tugas sempit.
3. Untuk tugas menulis, baca `writing-style-patterns.md` dan `empirical-corpus-profile.md` sebelum menyusun kerangka.
4. Untuk tugas diagram, baca `uml-and-diagram-conventions.md` sebelum menulis kode Mermaid, PlantUML, draw.io, atau gambar lain.
5. Untuk audit, baca `alur-audit.md`, `konflik-visual-lampiran.md`, dan bagian empiris yang relevan. Laporkan matriks lebih dulu, jangan langsung mengubah berkas.

## Hierarki otoritas

Gunakan urutan ini saat aturan berbeda:

1. Pedoman resmi PI Informatika 2025 dan instruksi tertulis pembimbing/prodi.
2. Ketentuan administratif resmi yang masih berlaku.
3. Pola empiris mayoritas korpus terbaru sebagai default bila pedoman diam atau ambigu.
4. Preferensi agen atau estetika umum.

Beri label pada setiap klaim: `WAJIB` (pedoman eksplisit), `SARAN` (praktik baik), `POLA` (mayoritas korpus, bukan aturan), `CONTOH` (ilustrasi), `AMBIGU` (pedoman bertentangan). Jangan pernah mengubah `POLA` menjadi `WAJIB` diam-diam.

## Kontrak kerja agen

- Jangan mengarang data, angka hasil, sitasi, nama pejabat, tanggal, tanda tangan, atau tautan. Tulis placeholder untuk informasi yang belum ada.
- Jangan menyatakan naskah lulus bila ada butir `tidak sesuai` atau `belum dapat diuji`.
- Kutip angka korpus hanya setelah memeriksa file `empirical-corpus-profile.md`; jangan menghitung ulang dari ingatan.
- Jangan memakai em dash. Gunakan koma, titik dua, atau tanda hubung biasa.
- Jaga bahasa Indonesia baku untuk naskah; istilah asing yang belum terserap dimiringkan, kecuali nama.
- Saat membuat diagram, tulis label Bahasa Indonesia yang konsisten dengan use case, kelas, tabel, dan nama berkas.
- Saat membuat kode atau skrip, verifikasi dengan eksekusi nyata sebelum mengklaim selesai.

## Alur kerja ringkas per tugas

### Draf naskah baru

1. Baca `SKILL.md`, `draf-dokumen.md`, `writing-style-patterns.md`, lalu `empirical-corpus-profile.md`.
2. Susun kerangka bab sesuai tipe PI (aplikasi/web, ML/data, IoT, game, keamanan, analisis).
3. Tulis Bab 1 dengan 5 subbagian dan 1.1 beberapa alinea (korpus: median 6 alinea, sekitar 360-400 kata).
4. Isi Bab 2 per istilah kunci dan tambahkan penelitian terdahulu bila relevan.
5. Rencanakan Bab 3 mengikuti urutan tipe PI; diagram digenerate dari `uml-and-diagram-conventions.md`.
6. Tulis Bab 4 dengan kesimpulan yang menjawab 1.3 dan saran yang konstruktif.
7. Buat daftar pustaka hanya dari sumber yang benar-benar dirujuk; tandai sumber yang belum diverifikasi.

### Audit naskah

1. Kumpulkan naskah versi terakhir, PDF render, dan pedoman asli bila ada.
2. Jalankan `python3 scripts/validate.py` hanya untuk paket skill, bukan naskah.
3. Periksa isi, struktur, sitasi, format, visual, dan administrasi sesuai `alur-audit.md`.
4. Laporkan matriks `Aturan | Status | Bukti lokasi naskah | Halaman pedoman | Tindakan` dengan status `sesuai`, `tidak sesuai`, `belum dapat diuji`, atau `pedoman ambigu`.
5. Untuk temuan yang muncul berulang di korpus (misalnya spasi `Gambar 3. 1`, abstrak lebih dari 200 kata), tetap nilai terhadap pedoman, bukan terhadap kebiasaan korpus.

### Generate UML dan diagram

1. Pilih diagram yang sesuai tipe PI dan pertanyaan yang dijawab.
2. Gunakan `uml-and-diagram-conventions.md` untuk anatomi, jumlah, penamaan, dan caption.
3. Tulis sumber diagram dalam PlantUML, Mermaid, atau draw.io XML bila memungkinkan; hindari generator gambar AI untuk diagram teknis.
4. Beri latar putih, garis hitam, tanpa warna dekoratif, label terbaca.
5. Sisipkan caption di bawah gambar, rujuk nomornya di paragraf sebelum gambar, dan cocokkan dengan Daftar Gambar.
6. Verifikasi hasil render secara visual dan cocokkan label dengan teks.

### Penelitian terdahulu

1. Baca `penelitian-terdahulu.md`.
2. Verifikasi setiap artikel dari teks lengkap atau metadata penerbit.
3. Isi tabel hanya dengan fakta yang dilacak ke sumber; tandai `belum terverifikasi`.
4. Tulis sintesis gap setelah tabel, bukan klaim `belum ada penelitian`.

## Prompt siap pakai

- `Gunakan skill pedoman-pi-informatika-gunadarma-2025. Baca SKILL.md dan referensi yang relevan. Buat kerangka PI Informatika untuk topik [topik], tandai setiap butir sebagai WAJIB/SARAN/POLA, dan jangan mengarang data.`
- `Audit naskah PI ini terhadap pedoman 2025 dan profil empiris korpus. Laporkan matriks aturan, status, bukti lokasi, halaman pedoman, dan tindakan. Jangan mengubah berkas dulu.`
- `Buat Use Case Diagram dan Activity Diagram untuk sistem [nama] dengan aktor [aktor]. Ikuti uml-and-diagram-conventions.md, tampilkan sumber PlantUML/Mermaid, caption, dan rujukan teksnya.`
- `Perbaiki abstrak ini agar maksimal 200 kata per bahasa, satu paragraf, memuat masalah, tujuan, metode, hasil, simpulan, dan kata kunci 3-5 alfabetis. Jangan mengubah angka hasil.`

## Kompatibilitas agen

Skill dapat dipasang di direktori skill agen yang membaca `SKILL.md` (Claude Code, Codex, Hermes), atau disalin sebagai aturan proyek untuk Cursor, Windsurf, dan Copilot. Untuk agen tanpa mekanisme skill, sertakan `SKILL.md` dan `references/` sebagai konteks tugas atau rujuk path berkasnya. Tidak ada instruksi yang bergantung pada tool tertentu; semua verifikasi bisa dilakukan dengan shell, Python, dan pembaca PDF standar.
