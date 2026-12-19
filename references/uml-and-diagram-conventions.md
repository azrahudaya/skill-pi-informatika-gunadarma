# Konvensi UML dan diagram PI Informatika dari korpus 2025-2026

Panduan ini berdasarkan 148 karya inti, 567 caption diagram UML dari 56 karya, 516 halaman diagram UML unik, dan 72 halaman diagram yang diperiksa visual (8 lembar kontak). Pedoman resmi tidak mewajibkan jenis diagram tertentu; frekuensi di bawah adalah `POLA`, bukan `WAJIB`.

## 1. Diagram yang dipakai menurut tipe PI

| Tipe PI | Diagram utama | Diagram pendukung | Catatan korpus |
| --- | --- | --- | --- |
| Web, sistem informasi, mobile | Use Case, Activity, Class, ERD, Struktur Navigasi, Rancangan Halaman | Deployment, Sequence, Flowchart | 73% karya web memakai UML; 67% mobile |
| Machine learning, data | Flowchart tahapan/CRISP-DM, diagram arsitektur model, grafik evaluasi | Use Case/Activity bila hasil dideploy sebagai aplikasi | 32% karya ML memakai UML Bab III; 60% memakai tahapan CRISP-DM |
| Game | Use Case, Activity/Flowchart, Struktur Navigasi, Storyboard | Class, Rancangan UI | 33% karya game memakai UML; black box 83%, SUS 67% |
| IoT | Diagram blok, skema rangkaian, Flowchart | Use Case aplikasi pemantau bila ada | 22% karya IoT memakai UML; Prototype 100% |
| Keamanan | Topologi jaringan, Flowchart skenario | Use Case/Activity bila ada aplikasi | 31% karya keamanan memakai UML; klasifikasi memakai metrik ML |

Urutan yang lazim di Bab III untuk aplikasi web: Use Case -> Activity -> Class -> ERD -> Struktur Navigasi -> Rancangan Halaman -> Hasil Tampilan. Use Case biasanya dibuat terpisah per aktor (User dan Admin), bukan satu diagram raksasa.

## 2. Frekuensi dan ukuran

| Diagram | Karya | Jumlah gambar | Rata-rata per karya |
| --- | ---: | ---: | ---: |
| Activity Diagram | 53 | 333 | 6,3 |
| Use Case Diagram | 62 | 100 | 1,6 |
| Class Diagram | 29 | 29 | 1,0 |
| Entity Relationship Diagram | 20 | 20 | 1,0 |
| Deployment Diagram | 16 | 25 | 1,6 |
| Sequence Diagram | 9 | 22 | 2,4 |

Activity Diagram mendominasi karena satu sistem biasanya dipecah menjadi 4-8 proses (Login, Kelola Data, Transaksi, Riwayat, Logout). Class dan ERD hampir selalu satu diagram per sistem.

## 3. Anatomi dan aturan generate per diagram

### Use Case Diagram

- Aktor: figur stick figure di luar batas sistem, label `User`, `Admin`, `Pengguna`, `Pemilik`, `Pelanggan`, `Siswa`, `Guru`, atau `Kasir`. Satu diagram per aktor atau satu diagram dengan dua aktor; keduanya lazim. Korpus lebih sering memisah `Use Case Diagram User` dan `Use Case Diagram Admin`.
- Batas sistem: kotak persegi panjang yang membungkus semua elips. Standar UML mewajibkan batas sistem; visual korpus menunjukkan sebagian karya menghilangkannya. Tetap gambar batas sistem dan beri nama sistem di bagian atas. Jangan mengklaim pedoman PI mewajibkan bentuk ini.
- Use case: elips, label frasa verba Title Case dalam Bahasa Indonesia, misal `Melihat Dashboard`, `Melakukan Booking`, `Mengelola Booking`, `Mengelola Servis`, `Melihat Riwayat Booking`, `Login User`. Jumlah 3-8 per diagram; lebih dari 10 mulai padat.
- Relasi: garis biasa aktor ke use case; panah putus-putus `<<include>>` ke `Login User` atau `Login Admin` (pola sangat sering); `<<extend>>` opsional.
- Hindari use case mekanis (`Menekan Tombol`, `Membuka Halaman`, `Mengetik Nama`).
- Caption: `Gambar 3.x Use Case Diagram User` atau `Gambar 3.x Use Case Diagram Admin`. Label aktor harus sama dengan nama peran di Activity, Class, dan tabel database.

### Activity Diagram

- Swimlane vertikal 2-4 kolom, header di atas. Kombinasi paling lazim `User | Sistem | Database`, lalu `Pengguna | Admin | Sistem`, `Pembeli | Sistem | Penjual`, `Pengguna | Sistem`. Beberapa karya memakai dua kolom tanpa database.
- Simbol: status awal lingkaran solid hitam; aktivitas persegi panjang berujung bulat; keputusan belah ketupat dengan label `Ya`/`Tidak`; status akhir lingkaran cincin dengan inti hitam; panah aliran dari atas ke bawah.
- Satu diagram per proses bisnis, misal `Activity Diagram Login`, `Activity Diagram Melakukan Booking`, `Activity Diagram Kelola Produk`, `Activity Diagram Logout`. Caption boleh menyebut aktor: `Activity Diagram Melakukan Booking (User)`.
- Ukuran maksimal yang nyaman: 8-12 aktivitas, 1-3 keputusan, 1 loop. Untuk proses panjang, pecah menjadi beberapa diagram, bukan satu gambar penuh.
- Loop harus kembali ke titik sebelum keputusan, bukan ke tengah proses. Semua cabang decision harus punya ujung (merge atau end).

### Class Diagram

- Kotak kelas tiga kompartemen: nama kelas (Title Case, singular), atribut, metode. Contoh atribut `id_booking`, `nama`, `tanggal`; metode `login()`, `tambahBooking()`, `editServis()`, `hapusBooking()`.
- Relasi dengan multiplicity `1`, `*`, `1..*`, label verba: `melakukan`, `memiliki`, `mengelola`. Arah asosiasi konsisten.
- Jumlah 4-8 kelas per diagram. Kelas harus konsisten dengan entitas ERD, tabel database, dan use case (`Mengelola Booking` bersesuaian dengan kelas `Booking` dan tabel `booking`).
- Caption `Gambar 3.x Class Diagram` atau `Gambar 3.x Class Diagram <Nama Sistem>`.

### Entity Relationship Diagram

- Satu diagram per basis data. Notasi yang teramati: crow's foot dengan tabel entitas (paling lazim), Chen dengan elips atribut, atau kotak entitas dengan garis dan label kardinalitas.
- Nama entitas singular atau nama tabel (`user`, `booking`, `servis`); tandai `PK` dan `FK`; garis relasi dengan kardinalitas `1`, `N`, atau `1..N`.
- Sering disertai subbagian `Perancangan Basis Data` berisi tabel kamus data per entitas. Jangan menduplikasi atribut yang tidak konsisten antara ERD, tabel, dan Class Diagram.
- Caption `Entity Relationship Diagram (ERD)` atau `Gambar 3.x Entity Relationship Diagram <Nama Sistem>`.

### Sequence Diagram

- Lifeline kiri ke kanan: aktor, antarmuka, controller/API, backend, database. Garis hidup vertikal putus-putus, kotak aktivasi tipis.
- Pesan berurutan dari atas ke bawah; panah solid untuk permintaan, panah putus-putus untuk respons. Beri nomor hanya jika alurnya panjang.
- Nama pesan berupa aksi bisnis (`Submit booking`, `Validasi data`, `Simpan data`), bukan nama fungsi internal yang tidak ada di kode.
- Caption `Sequence Diagram <Nama Proses>`.

### Deployment Diagram

- Node 3D atau kotak: perangkat pengguna, web server, API server, database server, layanan eksternal. Hubungkan dengan garis dan label protokol (`HTTPS`, `SQL`, `REST`).
- Hanya dipakai bila arsitektur fisik/jaringan benar-benar dibahas. Jangan mengarang server yang tidak ada di Bab III.

### Flowchart

- Simbol standar: terminator oval, proses persegi panjang, keputusan belah ketupat, input/output jajar genjang, konektor lingkaran. Alur utama dari atas ke bawah.
- Label keputusan `Ya`/`Tidak`; hindari panah bercabang tanpa keputusan. Bila memakai swimlane, ikuti aturan Activity Diagram.
- Untuk ML, flowchart sering dipakai untuk tahapan penelitian (CRISP-DM); untuk IoT, flowchart alur alat.
- Caption `Flowchart <Nama Proses>` atau `Flowchart Sistem <Nama>`.

### Struktur Navigasi

- Struktur pohon/hierarki kotak halaman dari menu utama ke submenu, atau alur linier untuk wizard.
- Buat terpisah untuk tiap peran (`Struktur Navigasi Pengguna (user)`, `Struktur Navigasi Administrator (admin)`). Subbagian `Struktur Navigasi` muncul di 88 karya.
- Kotak berisi nama halaman/menu yang sama dengan nama file atau route di implementasi. Tandai status login bila perlu.
- Caption `Gambar 3.x Struktur Navigasi Pengguna (user)`.

### Wireframe, mockup, dan rancangan antarmuka

- Gunakan kotak abu-abu/putih, placeholder teks, tombol berbentuk persegi; tanpa foto stok dan tanpa warna dekoratif. Mockup multi-panel disusun grid 2x2 atau baris 4 panel dengan nomor panel.
- Caption `Rancangan Halaman <Nama Halaman>` atau `Rancangan Antarmuka <Nama>`. Setelah implementasi, tampilkan tangkapan layar hasil dengan caption `Tampilan Halaman <Nama>` atau `Hasil <Nama>`.
- Teks di dalam screenshot harus terbaca pada skala cetak; gunakan screenshot langsung, bukan foto layar.

### Diagram arsitektur, blok, dan model

- Blok berlabel jelas, aliran data berpanah, kelompokkan berlapis (`Input -> Proses -> Output`, `Frontend -> Backend -> Database`, `Input Layer -> Hidden Layer -> Output`).
- Untuk model ML, tulis lapisan dan ukuran tensor bila relevan (`Conv2D 3x3`, `GlobalAveragePooling2D`, `Dense 128`). Caption `Arsitektur Model <Nama>` atau `Diagram Blok Sistem`.
- Hindari menempelkan kode arsitektur sebagai gambar diagram.

## 4. Spesifikasi gaya generate

Default untuk semua diagram:

- Latar putih `#FFFFFF`, garis dan teks hitam, isian abu-abu muda atau putih. Hindari gradien, bayangan, 3D, warna neon, ikon kartun. Korpus memang memuat pengecualian berwarna (header swimlane hijau, elips biru), tetapi default monokrom paling aman untuk cetak dan konsisten dengan pedoman visual.
- Font sans-serif (Arial, Helvetica, atau default draw.io), ukuran label minimal 10 pt pada ukuran cetak A4, judul kelas/aktor 11-12 pt. Garis 1-1.5 pt. Panah solid untuk aliran, putus-putus untuk `include`, `extend`, dan respons.
- Ekspor PNG 300 DPI atau SVG. Jangan pakai generator gambar AI untuk diagram teknis; pakai PlantUML, Mermaid, draw.io, atau alat vektor.
- Satu diagram satu pertanyaan. Maksimal 8-12 node per diagram alur, 3-8 use case, 4-8 kelas. Jangan memaksa semua proses dalam satu gambar.
- Label Bahasa Indonesia, Title Case, konsisten dengan istilah di Bab II dan nama tabel/kode. Nama aktor konsisten di semua diagram.
- Caption di bawah tengah gambar, `Gambar 3.x <Judul>`, 12 pt Times New Roman, tanpa titik di akhir, tanpa spasi setelah titik nomor (`Gambar 3.1`, bukan `Gambar 3. 1`). Rujuk nomor gambar di paragraf sebelum gambar.
- Semua diagram masuk ke Daftar Gambar dengan nomor dan halaman yang sama.

## 5. Pola prosa pengantar diagram

Kalimat yang lazim dan boleh dipakai sebagai kerangka:

- `Use case diagram pada sistem [nama] menggambarkan interaksi antara [aktor] dengan sistem dalam [proses].`
- `Activity diagram [proses] pada (Gambar 3.x) menjelaskan alur [proses] yang dilakukan oleh [aktor].`
- `Class diagram menggambarkan struktur kelas serta hubungan antar kelas dalam sistem yang dapat dilihat pada (Gambar 3.x).`
- `Entity Relationship Diagram (ERD) menggambarkan hubungan antar entitas dan atribut pada basis data [nama].`
- `Struktur navigasi [peran] ditunjukkan pada Gambar 3.x.`
- `Pada Gambar 3.x ditunjukkan [objek] yang digunakan untuk [fungsi].`
- `Berdasarkan Gambar 3.x, [deskripsi alur/komponen].`

Taruh diagram setelah paragraf yang memperkenalkannya, atau letakkan paragraf penjelas singkat sebelum gambar. Jangan menaruh gambar tanpa rujukan nomor.

## 6. Contoh sumber diagram

PlantUML, Use Case:

```plantuml
@startuml
left to right direction
skinparam monochrome true
skinparam shadowing false
actor "User" as user
actor "Admin" as admin
rectangle "Sistem Reservasi" {
  usecase "Melihat Dashboard" as uc1
  usecase "Melakukan Booking" as uc2
  usecase "Mengelola Booking" as uc3
  usecase "Login User" as login
}
user -- uc1
user -- uc2
uc1 ..> login : <<include>>
uc2 ..> login : <<include>>
admin -- uc3
uc3 ..> login : <<include>>
@enduml
```

PlantUML, Activity dengan swimlane:

```plantuml
@startuml
skinparam monochrome true
|Pengguna|
start
:Membuka halaman booking;
:Memilih jadwal;
:Submit booking;
|Sistem|
:Validasi data booking;
if (Data valid?) then (Ya)
  |Database|
  :Simpan data booking;
  |Sistem|
  :Menampilkan pesan berhasil;
else (Tidak)
  :Menampilkan pesan error;
endif
stop
@enduml
```

PlantUML, Class:

```plantuml
@startuml
skinparam monochrome true
skinparam shadowing false
class User {
  id_user
  nama
  email
  login()
}
class Booking {
  id_booking
  id_user
  tanggal
  tambahBooking()
}
User "1" -- "*" Booking : melakukan
@enduml
```

Mermaid, ERD:

```mermaid
erDiagram
  USER ||--o{ BOOKING : melakukan
  USER {
    int id_user PK
    string nama
    string email
  }
  BOOKING {
    int id_booking PK
    int id_user FK
    date tanggal
  }
```

Mermaid, Sequence:

```mermaid
sequenceDiagram
  actor User
  participant UI
  participant API
  participant DB
  User->>UI: Submit booking
  UI->>API: POST /booking
  API->>DB: Simpan data
  DB-->>API: OK
  API-->>UI: Respons
  UI-->>User: Pesan berhasil
```

Mermaid, Flowchart:

```mermaid
flowchart TD
  A([Mulai]) --> B[Pengumpulan data]
  B --> C{Data valid?}
  C -- Ya --> D[Pelatihan model]
  C -- Tidak --> E[Perbaiki data]
  E --> B
  D --> F([Selesai])
```

## 7. Daftar periksa audit diagram

1. Jenis diagram sesuai tipe PI dan tidak berlebihan. Web memakai Use Case, Activity, Class/ERD, navigasi, wireframe; ML memakai flowchart, arsitektur, grafik; IoT memakai blok, rangkaian, flowchart.
2. Semua diagram dirujuk di teks dengan nomor (`Gambar 3.x`), caption di bawah, Title Case, tanpa akhir titik.
3. Nomor caption tidak berspasi (`Gambar 3.1`, bukan `Gambar 3. 1`) dan sinkron dengan Daftar Gambar.
4. Use case: batas sistem ada, aktor di luar kotak, use case berbentuk verba, tidak ada aksi mekanis, `include` ke login konsisten.
5. Activity: swimlane konsisten, ada start dan end, decision punya Ya/Tidak, tidak ada panah buntu.
6. Class/ERD: atribut dan relasi konsisten dengan tabel database dan use case; multiplicity masuk akal.
7. Gaya: monokrom, latar putih, label terbaca, tidak ada gambar buram atau tangkapan layar kanvas editor.
8. Penamaan aktor, kelas, tabel, dan menu sama di seluruh dokumen.
9. Jumlah diagram wajar: 1 use case per aktor, 4-8 activity, 1 class, 1 ERD, 1 navigasi per peran.
10. Catat temuan sebagai `POLA` atau `SARAN` bila menyangkut kebiasaan, dan `WAJIB` hanya bila melanggar pedoman eksplisit (caption, rujukan, penomoran bab).
