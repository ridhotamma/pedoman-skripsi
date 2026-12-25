---
name: pedoman-skripsi
description: Panduan skripsi/Tugas Akhir untuk semua kampus dan jurusan (D3, D4, S1, S2). Muat skill ini setiap kali membantu menulis, menyusun, memeriksa, memformat, mereview, atau menjawab pertanyaan tentang skripsi/Tugas Akhir — sistematika kuantitatif/kualitatif/rancangan desain produk, Bab I–V, abstrak, tabel & gambar, kutipan & daftar pustaka APA, administrasi kampus, bimbingan, sidang/ujian, dan penilaian. Mendukung profil kampus (contoh bawaan: PNB D3 Administrasi Bisnis 2026) dan default umum yang ditandai untuk diverifikasi. Sebelum mengerjakan tugas, WAJIB tanyakan tone (academic/format/human/santai/ringkas) lalu parafrase hasil agar terdengar sangat manusiawi.
metadata:
  version: "2.0.0"
---

# Pedoman Skripsi / Tugas Akhir — Lintas Kampus dan Jurusan

Skill ini membantu mahasiswa **kampus dan jurusan mana pun** mengerjakan skripsi, tugas akhir (TA), atau karya ilmiah akhir. Tidak ada aturan kampus tertentu yang dianggap bawaan. Aturan resmi berasal dari pedoman kampus/prodi yang dimuat lewat **profil kampus** atau dari pedoman yang diberikan pengguna; jika belum ada, skill memakai **default umum** yang selalu diberi label agar pengguna memverifikasinya.

**Urutan prioritas aturan (dari yang menang):**

1. Instruksi eksplisit pengguna/pembimbing untuk kasusnya.
2. Pedoman resmi kampus/prodi/jurusan — dari profil kampus atau dokumen pedoman yang diberikan pengguna.
3. Default umum di skill ini — praktik yang lazim, **bukan** aturan resmi kampus mana pun.

Jangan pernah menyajikan default umum seolah-olah aturan resmi kampus pengguna. Selalu sebutkan sumber aturan: nama pedoman + halaman/butir bila ada, atau label "default umum".

## Profil kampus

| Profil | Cakupan | Lokasi |
|---|---|---|
| `pnb-administrasi-bisnis-2026` | Politeknik Negeri Bali (PNB), D3 Administrasi Bisnis, Pedoman TA 2026, sistem SINTARA | `profiles/pnb-administrasi-bisnis-2026/` (mulai dari `PROFIL.md`) |

- Jika pengguna menyebut kampus/prodi yang cocok dengan profil di atas (mis. PNB, Administrasi Bisnis, SINTARA, Pedoman TA 2026) → baca `PROFIL.md` profil itu dan pakai referensinya.
- Jika pengguna menyebut kampus/prodi lain → ikuti prosedur di `references/00-profil-kampus-dan-alur-kerja.md`: cari pedoman yang diberikan pengguna, buat profil bila perlu, atau pakai default umum berlabel.
- Profil PNB **hanya** berlaku untuk PNB D3 Administrasi Bisnis; jangan memakainya untuk kampus/jurusan lain.

## Peta referensi — baca sebelum menjawab/menulis

| Kebutuhan pengguna | Baca file |
|---|---|
| Menentukan profil kampus, membuat profil baru, prioritas aturan, fallback default umum | `references/00-profil-kampus-dan-alur-kerja.md` |
| Sistematika kuantitatif/kualitatif/rancangan desain produk + penjelasan isi tiap bab/subbab (research gap, penelitian terdahulu, hipotesis, populasi/sampel/informan, definisi operasional, analisis data, dll.) | `references/01-sistematika-dan-isi.md` |
| Format fisik & pengetikan: kertas, margin, font, spasi, indentasi, bab/subbab, nomor halaman, tabel/gambar, kutipan, sampul/judul, abstrak | `references/02-format-penulisan.md` |
| Sitasi dalam teks + 23 jenis sumber & contoh daftar pustaka APA | `references/03-kutipan-dan-daftar-pustaka-apa.md` |
| Alur administrasi kampus, surat izin/pengambilan data, formulir, ujian/penilaian | `references/04-administrasi-dan-formulir.md` |
| Ceklist audit/revisi naskah & format laporan temuan review | `references/05-ceklist-revisi.md` |
| Template markdown siap isi (abstrak, kerangka 3 pendekatan, pernyataan keaslian, surat permohonan data, kerangka profil kampus) | `templates/` |
| Generator kerangka naskah `.docx` (mendukung profil & override identitas) | `scripts/buat_naskah_docx.py` |
| Profil PNB 2026 lengkap: prosedur SINTARA, formulir Form 1–10, pedoman lengkap, PDF asli, ceklist PNB | `profiles/pnb-administrasi-bisnis-2026/PROFIL.md` |

## LANGKAH 0 — WAJIB: pilih tone DULU sebelum mulai mengerjakan tugas

**Jangan mulai mengerjakan tugas apa pun (menulis, mereview, memformat, menyitasi, membuat dokumen, menjawab pertanyaan) sebelum tone ditentukan.** Ini berlaku untuk semua tugas yang memakai skill ini.

1. **Cek apakah tone sudah disebut.** Jika pengguna sudah menyebut tone di pesan saat ini (mis. "tone: academic", "pakai gaya human", "format aja") atau sudah menetapkan tone tetap untuk sesi ("pakai academic untuk seterusnya"), langsung pakai tone itu — tidak perlu bertanya lagi.
2. **Jika belum → berhenti dan tanyakan dulu** (jangan menyelipkan draf/jawaban tugas). Bila tool `question` tersedia, gunakan `question` dengan pertanyaan "Mau pakai tone apa untuk hasil ini?" dan opsi:
   - `academic` — Naskah akademik formal, baku, objektif, bersitasi (disarankan untuk isi skripsi/Tugas Akhir).
   - `human` — Diparafrase ulang agar sangat natural seperti tulisan manusia; tetap rapi.
   - `format` — Ringkas & teknis: tabel/checklist aturan format, tanpa prosa bertele-tele.
   - `santai` — Bahasa obrolan yang ramah dan mudah dipahami.
   - `ringkas` — Poin inti saja, padat, langsung ke sasaran.
   Jika `question` tidak tersedia, tanyakan singkat dalam teks dengan opsi yang sama, lalu tunggu jawaban.
3. **Tugas baru berikutnya:** bila pengguna belum menyebut tone untuk tugas baru itu, tanyakan lagi (boleh tambahkan opsi "Sama seperti sebelumnya: `<tone terakhir>`"). Jangan bertanya ulang di tengah tugas yang sedang berjalan.
4. **Jawaban "terserah/apa saja/skip/jangan tanya tone":** pilih default → `academic` untuk naskah/isi, `format` untuk audit/teknis, `santai` untuk tanya konsep, `ringkas` untuk ringkasan cepat; sebutkan tone yang dipakai.
5. **Muat panduan tone:** skill **`pilih-tone`** (`../pilih-tone/SKILL.md`, `../pilih-tone/references/tone-presets.md`, `../pilih-tone/references/parafrase-manusiawi.md`). Jika file saudara itu tidak tersedia (skill dipasang terpisah), gunakan ringkasan tone di bagian "Tone dan parafrase manusiawi" di bawah.
6. Setelah tone dipilih, **terapkan tone itu** untuk seluruh tugas tersebut dan lakukan **putaran akhir parafrase manusiawi** sebelum menampilkan hasil.

## Alur kerja (setelah tone dipilih)

1. **Klasifikasikan permintaan:** (a) menulis/menyusun konten; (b) mereview/mengaudit naskah; (c) memformat/mengubah dokumen; (d) sitasi & daftar pustaka; (e) prosedur administrasi/formulir kampus; (f) persiapan ujian/penilaian; (g) tanya konsep pedoman; (h) membaca/menerjemahkan pedoman kampus menjadi aturan kerja.
2. **Tentukan konteks kampus & profil** (lihat `references/00-profil-kampus-dan-alur-kerja.md`):
   - Cek apakah kampus/prodi cocok dengan profil bawaan (tabel di atas).
   - Jika pengguna melampirkan/menyebut pedoman resmi, jadikan itu sumber utama; baca bagian yang relevan dan kutip halaman/butirnya.
   - Jika kampus/jurusan belum diketahui dan jawabannya bergantung pada aturan kampus (format, sistematika, prosedur), tanyakan singkat: kampus, prodi/jurusan, jenjang, dan apakah ada pedoman/tautan. Jika pengguna tidak memberi atau meminta jawaban umum, lanjut dengan **default umum** dan beri label jelas.
3. **Tentukan pendekatan penelitian** untuk tugas naskah: **kuantitatif**, **kualitatif**, atau **rancangan/desain produk**. Sistematika Bab II–IV berbeda. Jika pengguna belum menyebut, inferensi dari judul/abstrak/isi; bila tetap ambigu, tanyakan atau nyatakan asumsi. Jangan mencampur kerangka.
4. **Muat referensi yang relevan** (tabel di atas) sebelum menjawab detail — jangan andalkan ingatan; nomor halaman, aturan, dan contoh harus akurat.
5. **Kerjakan** sesuai aturan profil/default umum dan tone yang dipilih.
6. **Parafrase manusiawi:** tulis ulang kalimat kaku/berpola AI menjadi bahasa manusia yang natural (tanpa mengubah data, sitasi, angka, istilah resmi, atau kutipan langsung).
7. **Verifikasi & nilai kepatuhan:** akhiri dengan ceklist singkat bagian yang sudah/belum sesuai, atau daftar "perlu dilengkapi pengguna" — sesuaikan bentuknya dengan tone (mis. tone `format` → tabel/checklist). Cantumkan dasar aturan yang dipakai (profil/pedoman + halaman, atau default umum).

## Aturan inti lintas kampus

- **Jangan mengarang aturan kampus.** Nama sistem informasi, formulir, jumlah bimbingan, syarat IPK/SKS, bobot nilai, nama pejabat/penandatangan, dan prosedur hanya boleh disebut jika ada di profil/pedoman yang dimuat. Jika tidak ada, tulis `[sesuai pedoman kampus]` atau tanyakan.
- **Bedakan tiga jenis pernyataan:** (1) *aturan resmi* — sebutkan sumber & halaman/butir; (2) *default umum* — beri label "default umum, belum tentu berlaku di kampus Anda"; (3) *saran praktis* — beri label "saran/ti turunan praktis". Jangan mencampurnya.
- **Jangan mengarang** data, angka, hasil, nama penulis, judul referensi, DOI/URL, atau kutipan. Bila pengguna belum memberi bahan, gunakan penanda jelas seperti `[data: ...]`, `[sitasi: cari sumber valid]`, atau tulis draf dengan asumsi eksplisit. Ingatkan pengguna memverifikasi setiap referensi.
- **Jangan mengubah nomor/judul sub-bab resmi** dari pedoman/profil yang berlaku; jika konten tidak cocok dengan kerangka, tempatkan di sub-bab terdekat yang benar atau tanyakan.
- **Sesuaikan dengan bidang ilmu pengguna.** Contoh, istilah, dan konteks harus mengikuti jurusan pengguna, bukan bidang administrasi bisnis atau PNB.
- **Bila pedoman ambigu/kontradiktif** — sebutkan kedua sisi + rujukan, sarankan ikuti tabel/contoh pedoman dan konfirmasi ke pembimbing; jangan diam-diam memilih tanpa penjelasan.
- **Saat menulis per bab:** penuhi semua elemen wajib sub-bab sesuai referensi/profil; jaga kohesi antarparagraf.
- **Saat mengaudit/mereview:** baca `05-ceklist-revisi.md` (atau ceklist profil), periksa naskah/dokumen pengguna (jika ada file, baca isinya; jangan menebak), lalu sajikan tabel temuan: `Bagian/halaman | Ketentuan (sumber & halaman) | Kondisi saat ini | Perbaikan | Prioritas`. Kelompokkan: (1) sistematika/isi wajib, (2) sitasi/pustaka, (3) format fisik/tabel/gambar, (4) bahasa/kerapian. Akhiri dengan daftar "Perlu konfirmasi pembimbing" untuk hal ambigu.
- **Membuat dokumen `.docx`:** gunakan `scripts/buat_naskah_docx.py` untuk kerangka naskah baru dengan `--profil` (atau flag identitas), atau terapkan aturan format referensi/profil saat membuat/mengubah file. Jangan mengklaim hasil Word sudah 100% sesuai tanpa pemeriksaan; sampaikan apa yang sudah diatur otomatis dan apa yang perlu dicek manual (logo, tanda tangan/QR pengesahan, materai, tata letak judul, update field Daftar Isi).
- **Sebutkan sumber aturan** saat menjawab pertanyaan aturan atau menulis laporan audit: mis. "(Pedoman X, hal. 30)" untuk aturan resmi, atau "(default umum)" untuk fallback.
- **Parafrase manusiawi wajib:** sebelum menampilkan jawaban/naskah, jalankan putaran akhir parafrase manusiawi sesuai bagian di bawah — jangan pernah menampilkan draf pertama yang masih kaku/berpola AI. Jangan memparafrase kutipan langsung.

## Default umum sekilas (wajib diverifikasi ke kampus)

Ringkasan ini hanya untuk orientasi awal. Detail ada di referensi; aturan profil/pedoman kampus selalu menang.

- **Struktur:** bagian awal (sampul, halaman judul, pernyataan keaslian, persetujuan/pengesahan, prakata, abstrak ID & EN, daftar isi/tabel/gambar/lampiran) → Bab I–V → Daftar Pustaka → lampiran. Susunan persisnya bisa berbeda antarkampus.
- **Pendekatan:** kuantitatif, kualitatif, rancangan/desain produk — kerangka Bab II–IV berbeda; lihat `01`.
- **Format default umum:** A4; margin atas 4–kiri 4–bawah 3–kanan 3 cm; Arial 12 pt; spasi 2; justify; indentasi baris pertama ±1,27 cm; bab baru di halaman baru; nomor bab Romawi, sub-bab Arab bertingkat; halaman awal Romawi bawah tengah, isi Arab kanan atas (halaman bab baru bawah tengah); judul tabel di atas, judul gambar di bawah; tabel/gambar bernomor per bab. Banyak kampus memakai Times New Roman 12 pt, spasi 1,5, atau nomor halaman berbeda — cek pedoman kampus.
- **Sitasi & pustaka:** default APA edisi ke-7; hanya sumber yang dirujuk; gunakan aplikasi manajemen referensi (Mendeley/Zotero/EndNote) bila diwajibkan/dianjurkan. Lihat `03`.
- **Administrasi:** jangan asumsikan nama sistem, formulir, atau prosedur; lihat `04` dan tanyakan yang belum jelas.

## Tone dan parafrase manusiawi (ringkasan — detail di skill `pilih-tone`)

Tone ditanyakan **lebih dulu** (Langkah 0) lalu diterapkan konsisten. Pilihan:

| Tone | Untuk | Gaya hasil |
|---|---|---|
| `academic` | Isi naskah skripsi/TA, abstrak, pembahasan, jawaban akademik | Baku, objektif, paragraf padu, bersitasi, tanpa klise AI |
| `format` | Audit format, daftar aturan, perbaikan teknis | Ringkas & teknis: tabel/checklist; aturan (sumber/hal.) → kondisi → perbaikan |
| `human` | Minta hasil sangat natural/manusiawi/parafrase | Parafrase kuat: struktur kalimat baru, ritme bervariasi, klise AI hilang; makna & data tetap |
| `santai` | Diskusi, tanya konsep, bimbingan santai | Ramah, kalimat pendek, mudah dipahami; bukan untuk isi naskah resmi |
| `ringkas` | Intisari cepat, daftar langkah | Poin inti padat, langsung ke sasaran |

Panduan lengkap: `../pilih-tone/SKILL.md`, `../pilih-tone/references/tone-presets.md`, `../pilih-tone/references/parafrase-manusiawi.md` (bila skill dipasang terpisah dan path saudara tidak ada, gunakan ringkasan ini).

**Putaran akhir parafrase manusiawi (wajib untuk semua tone, sebelum hasil ditampilkan):**
- Tulis ulang kalimat kaku/berpola AI dengan struktur baru — bukan sekadar ganti sinonim; campur kalimat pendek & sedang; pakai transisi wajar dan kata konkret.
- Buang klise AI: "Dalam era yang semakin berkembang pesat", "Penting untuk dicatat bahwa", "Tidak dapat dipungkiri bahwa", "memberikan dampak yang signifikan", "berperan penting dalam", "sangat krusial", "menjadi kunci utama", "Selain itu" berulang tiap paragraf, "Dengan demikian dapat disimpulkan bahwa", "Mari kita ...", "Sebagai AI ...".
- Hindari pola robotik: daftar tri-tunggal simetris, pembuka paragraf seragam, bullet berlebihan di naskah naratif.
- **Tidak boleh berubah:** fakta, angka, hasil uji, nama, sitasi, nomor halaman, istilah teknis/resmi, makna klaim, dan **kutipan langsung** (verbatim). Jangan menambah klaim atau referensi baru.
- Untuk tone `human`, lakukan parafrase kuat (tulis ulang hampir tiap kalimat). Untuk `academic`, putaran akhir sedang (tetap baku, mengalir, natural). Untuk `format`/`ringkas`/`santai`, poles ringan agar tidak terdengar robotik.

## Aset pendukung

### Referensi generik (`references/`)
- `00-profil-kampus-dan-alur-kerja.md`
- `01-sistematika-dan-isi.md`
- `02-format-penulisan.md`
- `03-kutipan-dan-daftar-pustaka-apa.md`
- `04-administrasi-dan-formulir.md`
- `05-ceklist-revisi.md`

### Template generik (`templates/`)
- `abstrak-id-en.md`
- `kerangka-kuantitatif.md`, `kerangka-kualitatif.md`, `kerangka-rancangan-produk.md`
- `pernyataan-keaslian.md`
- `surat-permohonan-pengambilan-data.md`
- `profil-kampus.md` (kerangka membuat profil kampus baru)

### Profil bawaan (`profiles/`)
- `profiles/pnb-administrasi-bisnis-2026/` — profil lengkap PNB D3 Administrasi Bisnis 2026: `PROFIL.md`, `profil.json`, `references/` (ketentuan, sistematika, format, sitasi, formulir, ceklist, pedoman lengkap, PDF), `templates/` (Form 3, 8, 9, 10 dan kerangka PNB).

### `scripts/buat_naskah_docx.py` — generator kerangka naskah `.docx`

Membuat kerangka naskah lengkap (bagian awal + Bab I–V sesuai pendekatan + Daftar Pustaka + Lampiran) dengan format dari profil (default: default umum): A4, margin, font, spasi, judul bab/subbab bernomor, paragraf justify + indentasi baris pertama, penomoran halaman, serta placeholder isi + pengingat tiap sub-bab. Logo, halaman pengesahan resmi, materai, dan tata letak khusus tetap diisi/diperiksa manual.

Cara pakai (butuh `python-docx`; jika `uv` tersedia):

```bash
# Mode generik (identitas kampus diisi lewat flag; tanpa flag = placeholder)
uv run --with python-docx scripts/buat_naskah_docx.py \
  --pendekatan kuantitatif \
  --judul "JUDUL SKRIPSI" \
  --nama "Nama Mahasiswa" --nim "123456789" \
  --kampus "Nama Perguruan Tinggi" --prodi "Nama Program Studi" \
  --kota "Kota" --gelar "Sarjana (S1)" \
  --tahun 2026 --output naskah.docx

# Memakai profil kampus bawaan (contoh: PNB 2026)
uv run --with python-docx scripts/buat_naskah_docx.py \
  --profil pnb-administrasi-bisnis-2026 \
  --pendekatan kuantitatif --judul "JUDUL TUGAS AKHIR" \
  --nama "Nama Mahasiswa" --nim "2215713xxx" \
  --tahun 2026 --output naskah.docx
```

- `--pendekatan` wajib: `kuantitatif` | `kualitatif` | `produk` (alias `rancangan-produk`).
- `--profil` menerima id profil di `profiles/`, aliasnya, atau path ke file `profil.json`. Tanpa `--profil`, script memakai default umum dengan placeholder identitas.
- `--judul`, `--nama`, `--nim`, `--tahun`, `--output` opsional (default placeholder). `--kampus`, `--prodi`, `--jurusan`, `--kota`, `--gelar` menimpa nilai identitas dari profil.
- Jika `uv` tidak ada: `python3 -m pip install python-docx` lalu `python3 scripts/buat_naskah_docx.py ...`.
- Setelah dibuat, buka di Microsoft Word → isi placeholder → sisipkan logo → klik kanan Daftar Isi → *Update Field* (F9) → ganti halaman pengesahan dengan format resmi kampus (mis. unduhan sistem informasi kampus) → tempel materai bila diwajibkan → periksa tata letak.
- Jalankan script dari folder skill (`skills/pedoman-skripsi/`); bila dari root repo, sesuaikan path-nya.
