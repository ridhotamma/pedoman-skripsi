# 00 — Profil Kampus dan Alur Kerja Lintas Kampus

Dokumen ini mengatur cara skill `pedoman-skripsi` menentukan **aturan mana yang berlaku** untuk pengguna. Skill ini tidak terikat pada kampus, fakultas, program studi, jenjang, atau bidang ilmu tertentu.

## 1. Prinsip prioritas aturan

Urut dari yang paling mengikat:

| Prioritas | Sumber aturan | Cara menyebut di jawaban |
|---|---|---|
| 1 | Instruksi eksplisit pengguna/pembimbing untuk kasusnya | "Sesuai arahan pembimbing/pengguna ..." |
| 2 | Pedoman resmi kampus/fakultas/prodi (dari profil kampus atau dokumen yang diberikan pengguna) | "Menurut [nama pedoman], hal./butir ..." |
| 3 | Default umum di skill ini | "Default umum (belum tentu berlaku di kampus Anda)" |
| 4 | Saran praktis/turunan | "Saran praktis ..." |

Jika dua sumber bertentangan, sumber berprioritas lebih tinggi menang. Jika pedoman kampus sendiri ambigu, sebutkan kedua sisi dan sarankan konfirmasi ke pembimbing/prodi.

## 2. Data yang perlu diketahui sebelum menjawab aturan kampus

Tanyakan seperlunya (jangan menanyakan semuanya sekaligus bila tidak relevan):

1. **Kampus** (nama lengkap), **fakultas/jurusan**, **program studi**, **jenjang** (D3/D4/S1/S2).
2. **Istilah resmi karya akhir**: skripsi, tugas akhir (TA), proyek akhir, tesis, atau lainnya.
3. **Pedoman resmi** yang berlaku: judul, tahun/versi, tautan atau file (PDF/DOCX). Jika tidak ada, tanyakan apakah ada aturan dari pembimbing/prodi.
4. **Sistem informasi** yang dipakai untuk administrasi (nama sistem, alamat), bila relevan dengan pertanyaan.
5. Aturan spesifik yang sedang ditanyakan: sistematika, format, sitasi, jumlah bimbingan, syarat ujian, formulir, bobot nilai, dsb.

Jika pengguna tidak menyebut kampus/prodi dan pertanyaannya tidak bergantung pada aturan kampus (mis. "apa itu research gap?", "cara parafrase"), jawab dengan pengetahuan umum dan tidak perlu bertanya. Jika pertanyaannya bergantung pada aturan kampus (mis. "margin berapa?", "apakah harus pakai Form 8?"), tanyakan kampus/prodi/pedoman atau nyatakan asumsi default umum dengan jelas.

## 3. Alur penentuan profil

### Langkah 1 — Cek profil bawaan
Lihat folder `profiles/`. Setiap profil punya `PROFIL.md` (ringkasan aturan + peta referensi) dan `profil.json` (identitas + parameter format untuk generator `.docx`).

| Profil | Berlaku untuk | Pemicu |
|---|---|---|
| `pnb-administrasi-bisnis-2026` | Politeknik Negeri Bali, D3 Administrasi Bisnis, Pedoman TA 2026 | Pengguna menyebut PNB/Politeknik Negeri Bali + Administrasi Bisnis/D3, atau SINTARA, Form 1–10 PNB, Pedoman TA 2026 |

Jangan memakai profil PNB untuk kampus/jurusan lain, dan jangan menganggap aturan PNB sebagai default umum bagi semua orang.

### Langkah 2 — Pedoman dari pengguna
Jika pengguna memberi file/tautan pedoman kampus:
1. Baca dokumen sumber (PDF/DOCX/MD) dan cari bagian yang relevan.
2. Kutip aturan dengan nomor halaman/butir/bab.
3. Jika perlu, rangkum menjadi profil baru (lihat bagian 5) dan simpan di `profiles/<slug>/`.
4. Untuk aturan yang tidak tercantum di dokumen, jangan menebak; tulis "tidak diatur di pedoman yang diberikan" dan sarankan konfirmasi.

### Langkah 3 — Tanpa profil dan tanpa pedoman
Gunakan **default umum** dari referensi `01`–`05`. Wajib:
- Sebut di awal jawaban bahwa aturan kampus belum diketahui dan jawaban memakai default umum.
- Tandai butir yang wajib dicek ke kampus/pembimbing.
- Jangan menyebut angka/prosedur sebagai "aturan resmi".
- Untuk dokumen administratif (surat, formulir, pengesahan), gunakan placeholder `[sesuai pedoman kampus]` dan jangan mengarang nama sistem, nomor surat, pejabat, atau tanda tangan.

## 4. Mode kerja menurut kelengkapan informasi

| Kondisi | Yang dilakukan |
|---|---|
| Profil bawaan cocok | Baca `PROFIL.md` + referensi yang dirujuk; aturan profil menggantikan default umum. Sebut nama pedoman & halaman. |
| Pengguna memberi pedoman kampus | Jadikan pedoman itu sumber utama; baca bagian relevan; tawarkan menyimpan sebagai profil baru. |
| Pengguna hanya menyebut kampus/prodi | Cek profil bawaan; jika tidak ada, minta pedoman atau lanjut dengan default umum berlabel. |
| Pengguna tidak menyebut kampus/prodi | Jika aturan kampus penting, tanyakan singkat; jika tidak, jawab umum/default umum dan beri label. |
| Pengguna meminta banding antar kampus | Sajikan perbedaan sebagai tabel; sebutkan sumber tiap aturan; jangan mencampur. |

## 5. Membuat profil kampus baru

Gunakan kerangka `templates/profil-kampus.md`. Struktur folder yang disarankan:

```text
profiles/<slug-kampus-prodi-tahun>/
├── PROFIL.md          # ringkasan aturan, cakupan, peta referensi, sumber resmi
├── profil.json        # identitas + parameter format untuk generator .docx
├── references/        # aturan rinci per topik (ekstrak dari pedoman, sertakan halaman)
└── templates/         # formulir/format surat khas kampus (opsional)
```

Isi minimum `PROFIL.md`:
- Nama kampus, fakultas/jurusan, prodi, jenjang, istilah resmi karya akhir.
- Judul, tahun/versi, dan tautan/file pedoman resmi; tanggal akses.
- Cakupan (berlaku untuk siapa) dan peringatan bahwa profil tidak berlaku untuk kampus lain.
- Peta referensi: topik → file → halaman sumber.
- Aturan kunci yang sering ditanyakan (format, sistematika, sitasi, administrasi, ujian).
- Ambiguitas yang diketahui + cara menyikapinya.
- Perintah generator `.docx` dengan `--profil`.

Isi `profil.json` minimal:

```json
{
  "id": "slug-profil",
  "label": "Nama kampus — prodi (tahun pedoman)",
  "alias": ["alias1"],
  "institusi": "Nama Perguruan Tinggi",
  "prodi": "Nama Program Studi",
  "jurusan": "Nama Jurusan/Fakultas (opsional)",
  "kota": "Kota",
  "gelar": "Sarjana (S1)",
  "istilah_karya": "Skripsi",
  "materai": "Rp10.000",
  "format": {
    "font": "Times New Roman",
    "ukuran_font": 12,
    "ukuran_judul": 14,
    "ukuran_identitas": 12,
    "ukuran_blok_institusi": 14,
    "margin_atas_cm": 4,
    "margin_kiri_cm": 4,
    "margin_bawah_cm": 3,
    "margin_kanan_cm": 3,
    "spasi_teks": 1.5,
    "spasi_awal": 1.15,
    "spasi_abstrak": 1.0,
    "indentasi_cm": 1.27,
    "tab_subbab_cm": 1.27
  }
}
```

Field lain yang didukung `scripts/buat_naskah_docx.py` (opsional): `salam_pembuka_prakata`, `salam_penutup_prakata`, `catatan_halaman_pengesahan`, `logo_placeholder_sampul`, `logo_placeholder_judul`, `kalimat_pengajuan` (daftar baris), `baris_blok` (daftar baris blok institusi, boleh memakai `{tahun}`), `abstrak_maks_kata`, `kata_kunci_maks`, `catatan_sumber_teori`, `catatan_penelitian_terdahulu` (per pendekatan), `catatan_hipotesis`, `langkah_manual` (daftar langkah manual di akhir output CLI).

Validasi profil baru:
- [ ] Semua aturan berasal dari pedoman resmi dan menyebut halaman/butir.
- [ ] Tidak ada aturan kampus lain yang tercampur.
- [ ] Field yang tidak diatur pedoman dibiarkan memakai default script dan diberi catatan.
- [ ] Uji generator `.docx` dengan `--profil <id>`.

## 6. Jangan lakukan ini

- Mengarang nama sistem informasi kampus, formulir, nomor surat, pejabat, atau prosedur.
- Menganggap aturan PNB (atau kampus lain) berlaku universal.
- Menyebut default umum sebagai "ketentuan resmi".
- Menyalin angka (margin, jumlah bimbingan, bobot nilai, batas kata abstrak) tanpa mengecek sumber.
- Mengubah sistematika resmi tanpa arahan pembimbing.
