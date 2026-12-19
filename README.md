# Skill PI Informatika Gunadarma

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat&logo=python&logoColor=white)
![Agent](https://img.shields.io/badge/Agent-Claude_Code_%7C_Codex_%7C_Hermes_%7C_Cursor-412991?style=flat)
![Gunadarma University](https://img.shields.io/badge/Guidelines-Universitas_Gunadarma_2025-blue?style=flat)
![Corpus](https://img.shields.io/badge/Corpus-1.077_PI_2025--2026-2ea44f?style=flat)
![License](https://img.shields.io/badge/License-Proprietary-orange?style=flat)

![Thumbnail PI Informatika Gunadarma](assets/thumbnail.png)

AI agent skill for writing, structuring, auditing, and generating diagrams for Scientific Papers (Penulisan Ilmiah / PI) at Gunadarma University, Informatics study program. Basis: official 2025 guidelines plus an empirical profile of 1.077 recent PI works from the campus digital library (GDLib): 148 core works downloaded, 64 full texts analyzed, 567 UML diagram captions from 56 works, and 72 diagram pages inspected visually.

Compatible with Claude Code, OpenAI Codex, Hermes Agent, Cursor, Windsurf, GitHub Copilot, and any agent that can read Markdown files. Read the rule specification in [`SKILL.md`](SKILL.md).

## Workflow Architecture

```text
+------------------------------------------------------------------+
| Scientific Manuscript (Draft DOCX / LyX / Rendered PDF)          |
+-------------------------------|----------------------------------+
                                |
                                v
+------------------------------------------------------------------+
| Gunadarma PI 2025 Skill Engine, grounded in 1.077 recent PI      |
|                                                                  |
|  [Guideline 2025]    : 36 pages, 18 conflicts, page citations    |
|  [Empirical Profile] : Abstract, length, chapter, reference norms|
|  [Writing Patterns]  : Bab I-IV moves, sentence and citation use |
|  [UML & Diagrams]    : Use Case, Activity, Class, ERD, captions  |
|  [Visuals & Code]    : Monochrome charts, code appendix          |
|  [Agent Playbook]    : Reading map, authority order, prompts     |
+-------------------------------|----------------------------------+
                                |
                                v
+------------------------------------------------------------------+
| Evidence-Led Audit or Draft Deliverable                          |
|   - Status: sesuai / tidak sesuai / belum dapat diuji / ambigu   |
|   - Evidence: location in manuscript, guideline page, action     |
+------------------------------------------------------------------+
```

## Yang diperkuat di versi 1.1

| Berkas | Isi |
| --- | --- |
| `references/empirical-corpus-profile.md` | Metode sampling GDLib, komposisi 1.077 judul, 148 karya inti, 64 teks penuh, angka abstrak, panjang bab, referensi, caption, UML, metode, tipografi |
| `references/writing-style-patterns.md` | Pola judul, abstrak, Bab I sampai Bab IV per tipe PI, gaya kalimat, dan cacat yang sering muncul |
| `references/uml-and-diagram-conventions.md` | Kapan UML dipakai, jumlah dan urutan diagram, anatomi Use Case, Activity, Class, ERD, Sequence, Flowchart, Navigation, Wireframe, caption, contoh PlantUML/Mermaid, checklist audit |
| `references/agent-playbook.md` | Peta bacaan per tugas, hierarki otoritas `WAJIB`/`SARAN`/`POLA`/`AMBIGU`, kontrak kerja agen, prompt siap pakai |

Temuan kunci: web 73% dan mobile 67% memakai UML (terutama Use Case, Activity, Class, ERD), ML 32% memakai UML dan 60% memakai CRISP-DM. Activity Diagram mendominasi (333 gambar dari 53 karya). Cacat tersering: abstrak lebih dari 200 kata (70%), abstract Inggris tidak tersedia (51%), spasi nomor caption `Gambar 3. 1` (32%), DOI kurang (70% entri), dan subbagian level 4 (17%).

## Mulai di sini

Siapkan naskah PI versi terakhir. Untuk audit isi dan format yang lengkap, sertakan file sumber (misalnya DOCX atau LyX/LaTeX), PDF hasil render, dan PDF pedoman resmi. Kalau hanya ada teks, agent bisa memeriksa isi, tetapi tidak boleh memastikan margin, font, posisi caption, atau nomor halaman. Untuk sidang/pengumpulan, sertakan juga catatan revisi atau instruksi prodi terbaru bila ada. Jangan kirim identitas pribadi yang tidak diperlukan.

1. Pasang skill lewat petunjuk di bawah, lalu mulai sesi agent baru.
2. Berikan berkas yang tersedia dan pilih salah satu contoh permintaan.
3. Periksa laporan: tiap temuan harus punya lokasi di naskah, halaman pedoman, status, dan tindakan. Lihat [contoh laporan fiktif](examples/contoh-audit.md).

## Pasang skill

Salin `SKILL.md` bersama seluruh `references/`. Pilih target sesuai agent:

```sh
git clone git@github.com:azrahudaya/skill-pi-informatika-gunadarma.git
cd skill-pi-informatika-gunadarma
SKILL=pedoman-pi-informatika-gunadarma-2025

# Claude Code
DEST="$HOME/.claude/skills/$SKILL"

# OpenAI Codex
# DEST="$HOME/.agents/skills/$SKILL"

# Hermes Agent
# DEST="$HOME/.hermes/skills/productivity/$SKILL"

mkdir -p "$DEST/references"
cp SKILL.md "$DEST/"
cp -R references/. "$DEST/references/"
```

Untuk Cursor, Windsurf, atau GitHub Copilot, salin `SKILL.md` dan `references/` ke folder proyek (misal `.pi-skill/`), lalu arahkan rules/instructions agen ke `.pi-skill/SKILL.md`. Untuk agent lain tanpa mekanisme skill, lampirkan `SKILL.md` dan referensi yang relevan sebagai konteks tugas. Semua isi berupa Markdown dan skrip Python standar, tanpa API khusus vendor.

Mulai sesi baru agar agent mengenali skill. PDF pedoman resmi universitas tidak disertakan di dalam repository ini. Berikan file PDF resmi secara mandiri jika memerlukan audit kutipan dan tata letak yang presisi.

## Contoh permintaan

- **audit format:** "Pakai skill pedoman-pi-informatika-gunadarma-2025 untuk audit format dan isi naskah PI ini. Ini DOCX, PDF hasil render, dan PDF pedoman 2025. Buat matriks aturan, status, bukti lokasi naskah, halaman pedoman, dan tindakan. Tandai yang belum bisa diuji."
- **kerangka PI:** "Bantu buat kerangka PI Informatika untuk topik [topik] berdasarkan pedoman 2025 dan profil empiris korpus. Pisahkan aturan wajib dari contoh, dan jangan buat hasil penelitian atau sumber pustaka fiktif."
- **sidang:** "Cek kesiapan sidang PI saya berdasarkan berkas yang saya berikan. Bedakan syarat pedoman 2025 dari prosedur administrasi yang harus dicek ulang ke kanal resmi. Jangan mengirim berkas."
- **UML:** "Buat Use Case Diagram dan Activity Diagram untuk sistem [nama] dengan aktor [aktor]. Ikuti references/uml-and-diagram-conventions.md, tampilkan sumber PlantUML/Mermaid, caption, dan rujukan teksnya."
- **Penelitian terdahulu:** "Buat tabel perbandingan seperti contoh PI Nicky, tetapi verifikasi tiap metode dan hasil dari artikel asli. Bedakan dataset, protokol evaluasi, temuan, dan gap penelitian saya. Tandai artikel yang teks lengkapnya belum dibaca."
- **Grafik dan kode:** "Pilih visual hanya untuk hasil yang memang perlu diperjelas. Gunakan angka asli, hitam putih yang terbaca saat dicetak, caption dan daftar gambar yang tepat. Masukkan seluruh kode penelitian yang dipakai ke lampiran, lalu cocokkan PDF dan DOCX dengan berkas sumber serta hasil eksekusi."

Saat membuat draf naskah lengkap, pakai [panduan menulis](references/writing-style-patterns.md) dan [panduan inden dan placeholder](references/draf-dokumen.md): paragraf isi menjorok 1,25 cm sebagai pilihan format draf, sedangkan data yang belum diketahui memakai `(.....................)` dengan stabilo kuning. Angka inden itu bukan ketentuan eksplisit pedoman. Untuk tabel literatur pakai [panduan penelitian terdahulu](references/penelitian-terdahulu.md). Untuk UML dan diagram pakai [konvensi UML](references/uml-and-diagram-conventions.md). Untuk grafik, diagram dan listing program pakai [panduan visual dan lampiran kode](references/visual-dan-lampiran-kode.md). Semua panduan membedakan kewajiban pedoman dari pilihan penyajian dan pola korpus.

Hasil audit memakai status `sesuai`, `tidak sesuai`, `belum dapat diuji`, atau `pedoman ambigu`. [Alur audit](references/alur-audit.md) menjelaskan arti status dan bukti yang diperlukan. [Daftar konflik pedoman](references/ketidakselarasan.md) mencegah contoh lampiran dibaca sebagai aturan baru. Contoh keluaran bukan sertifikat kelulusan PI.

## Pemeriksaan paket

```sh
python3 scripts/validate.py
python3 -m unittest discover -s tests -v
```

Pemeriksaan ini menguji kelengkapan paket dan kontrak dokumentasi, bukan menjamin agent mengaudit naskah secara benar. [Skenario uji perilaku agent](tests/skenario-agent.md) tersedia untuk pengujian manual. Audit nyata tetap memerlukan naskah, sumber, render visual, dan pemeriksaan manusia.

## Hak penggunaan

Azra Hudaya belum menetapkan lisensi penggunaan ulang untuk teks skill ini (`license: Proprietary`). Ketersediaan repo secara publik dan petunjuk pemasangan bukan pernyataan izin untuk memakai ulang, memodifikasi, atau mendistribusikan teks skill. Hubungi pemilik untuk meminta izin atau menanyakan ketentuannya. PDF pedoman universitas tidak disertakan dan tidak dilisensikan ulang di sini. Periksa prosedur pengumpulan terbaru di kanal resmi prodi sebelum menyerahkan data atau berkas.

Dibuat oleh [Azra Hudaya](https://github.com/azrahudaya).
