---
title: "Google Sheets untuk Pemula: Tutorial Lengkap Langkah demi Langkah"
description: "Baru mengenal Google Sheets? Pelajari dasarnya dalam satu panduan: memasukkan data, rumus, format, pengurutan, filter, berbagi, dan pintasan yang menghemat waktu."
category: google-sheets
image: /images/google-sheets-for-beginners-tutorial.png
imageAlt: "Ilustrasi sampul tutorial Google Sheets untuk pemula dengan spreadsheet, rumus penjumlahan, dan bilah pemformatan."
tags: ["tutorial Google Sheets", "pemula", "spreadsheet", "mahasiswa"]
publishedDate: 2026-11-30
seoTitle: "Google Sheets untuk Pemula: Tutorial Langkah demi Langkah"
seoDescription: "Belajar Google Sheets dari nol: data, SUM dan AVERAGE, format, urutkan, filter, berbagi, dan pintasan. Panduan jelas untuk pelajar dan pekerja."
featured: true
status: published
---
Google Sheets adalah spreadsheet gratis yang berjalan di browser. Anda bisa memakainya untuk mencatat anggaran, nilai kelas, mengelola usaha kecil, atau berbagi daftar tugas dengan tim. Karena tersimpan otomatis dan berada di internet, file yang sama dapat dibuka dari ponsel, laptop, atau komputer kantor.

Tutorial ini membawa Anda dari lembar kosong menjadi tabel yang berguna dan mudah dibagikan. Tidak perlu pengalaman sebelumnya.

## Langkah 1: buat spreadsheet pertama Anda

1. Buka **sheets.google.com** dan masuk dengan akun Google.
2. Klik **Spreadsheet kosong**.
3. Klik "Spreadsheet tanpa judul" di kiri atas dan beri nama yang jelas, misalnya `Nilai kelas`.

Spreadsheet adalah kisi-kisi. Setiap kotak adalah **sel**, setiap garis mendatar adalah **baris** (1, 2, 3), dan setiap garis tegak adalah **kolom** (A, B, C). Alamat sel adalah kolom diikuti baris, misalnya `B2`.

## Langkah 2: masukkan data

Klik sebuah sel lalu ketik. Tekan **Enter** untuk turun atau **Tab** untuk ke kanan. Ketik tabel ini mulai dari **A1**:

| Nama | Matematika | IPA | Total | Rata-rata |
|---|---|---|---|---|
| Asha | 78 | 85 | | |
| Ben | 64 | 72 | | |
| Chen | 91 | 88 | | |

Letakkan judul kolom di baris pertama, satu informasi per sel, dan jangan biarkan ada baris kosong di dalam tabel. Dengan begitu pengurutan, filter, dan rumus akan bekerja dengan benar.

## Langkah 3: rumus pertama Anda

Setiap rumus diawali tanda `=`. Klik **D2** dan ketik:

```text
=SUM(B2:C2)
```

Tekan Enter. Hasilnya **163** (78 + 85). Sekarang klik **E2** dan ketik:

```text
=AVERAGE(B2:C2)
```

Hasilnya **81,5**. Untuk menyalin rumus ke bawah, pilih D2:E2 lalu seret kotak kecil di sudut kanan bawah sampai baris 4. Sheets menyesuaikan referensi tiap baris secara otomatis. Anda akan melihat:

| Nama | Total | Rata-rata |
|---|---|---|
| Asha | 163 | 81,5 |
| Ben | 136 | 68 |
| Chen | 179 | 89,5 |

Coba beberapa lagi:

```text
=MAX(B2:B4)      → 91, nilai Matematika tertinggi
=MIN(B2:B4)      → 64, nilai Matematika terendah
=ROUND(AVERAGE(B2:B4), 1)   → 77,7, rata-rata kelas untuk Matematika
```

<div class="callout">

**Penting:** pemisah argumen (koma `,` atau titik koma `;`) dan tampilan desimal bergantung pada pengaturan wilayah spreadsheet Anda. Jika rumus menampilkan galat penguraian, coba ganti `,` dengan `;`. Di banyak pengaturan, nama fungsi tetap dalam bahasa Inggris, seperti `SUM` dan `AVERAGE`. Nama menu di layar Anda juga bisa sedikit berbeda dari yang tertulis di sini.

</div>

## Langkah 4: atur format agar mudah dibaca

- Pilih baris judul lalu klik **Tebal** (atau Ctrl + B).
- Gunakan **Format → Angka** untuk menampilkan mata uang, persentase, atau tanggal.
- Gunakan tombol **warna isian** untuk memberi warna pada judul.
- Klik dua kali garis di antara dua huruf kolom untuk menyesuaikan lebar secara otomatis.

## Langkah 5: bekukan baris judul

Saat tabel memanjang, judul akan hilang ketika Anda menggulir. Klik **Lihat → Bekukan → 1 baris** agar judul tetap terlihat.

## Langkah 6: urutkan dan filter

- **Urutkan:** pilih tabel, lalu pilih **Data → Urutkan rentang → Opsi pengurutan rentang lanjutan**. Centang "Data memiliki baris header" dan urutkan menurut Total dari Z ke A untuk melihat hasil terbaik di atas.
- **Filter:** pilih tabel lalu klik **Data → Buat filter**. Panah kecil muncul di judul kolom untuk menampilkan baris tertentu saja.

## Langkah 7: tandai dengan pemformatan bersyarat

Untuk mewarnai merah total di bawah 140, pilih **D2:D4**, pilih **Format → Pemformatan bersyarat**, atur aturan **Kurang dari** `140`, pilih warna isian merah, lalu klik **Selesai**. Nilai 136 milik Ben akan tersorot.

## Langkah 8: bagikan spreadsheet

Klik tombol hijau **Bagikan**, masukkan alamat email, dan pilih peran:

| Peran | Bisa mengedit? |
|---|---|
| Pelihat | Tidak, hanya membaca |
| Pemberi komentar | Bisa berkomentar, tidak mengubah data |
| Editor | Ya, bisa mengedit penuh |

Jika membuat kesalahan, gunakan **File → Histori versi → Lihat histori versi** untuk kembali ke salinan sebelumnya.

## Pintasan yang layak dipelajari

| Windows | Mac | Fungsi |
|---|---|---|
| Ctrl + Z | Cmd + Z | Urungkan |
| Ctrl + C / V | Cmd + C / V | Salin dan tempel |
| Ctrl + Shift + V | Cmd + Shift + V | Tempel nilai saja |
| Ctrl + ; | Cmd + ; | Sisipkan tanggal hari ini |
| Ctrl + Spasi | Ctrl + Spasi | Pilih kolom |
| Shift + Spasi | Shift + Spasi | Pilih baris |

## Kesalahan umum pemula

- **Mengetik angka dengan simbol** (seperti `Rp 50.000`). Ketik 50000 lalu atur format selnya.
- **Menggabungkan sel** di dalam tabel data. Ini mengganggu pengurutan dan rumus.
- **Membiarkan baris kosong** di tengah tabel.
- **Mengetik hasil, bukan rumus.** Angkanya tidak akan berubah ketika data berubah.

## Belajar selanjutnya

Setelah nyaman, pelajari [10 fungsi yang harus dikenal pemilik usaha kecil](/google-sheets/google-sheets-functions-small-business/) dan [12 rumus Excel untuk karyawan baru](/excel/excel-basic-formulas-for-beginners/) (keduanya dalam bahasa Inggris).
