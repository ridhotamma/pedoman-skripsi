---
name: pedoman-ta-pnb
description: Pedoman resmi Tugas Akhir (skripsi) Prodi D3 Administrasi Bisnis, Jurusan Administrasi Bisnis, Politeknik Negeri Bali (Pedoman TA 2026). Muat skill ini setiap kali membantu menulis, menyusun, memeriksa, memformat, mereview, atau menjawab pertanyaan tentang skripsi/Tugas Akhir — sistematika kuantitatif/kualitatif/rancangan desain produk, Bab I–V, abstrak, tabel & gambar, kutipan & daftar pustaka APA, prosedur SINTARA, formulir Form 1–10, bimbingan, sidang/ujian, dan penilaian. Sebelum mengerjakan tugas, WAJIB tanyakan tone pilihan pengguna (academic/format/human/santai/ringkas) lalu parafrase hasil agar terdengar sangat manusiawi.
metadata:
  version: "1.1.0"
  source: "Buku Pedoman Penulisan Tugas Akhir Program Studi Administrasi Bisnis Tahun Akademik 2025/2026, Politeknik Negeri Bali"
---

# Pedoman Tugas Akhir (Skripsi) — D3 Administrasi Bisnis, Politeknik Negeri Bali 2026

Skill ini membungkus *Buku Pedoman Penulisan Tugas Akhir Program Studi Administrasi Bisnis Tahun Akademik 2025/2026* (Politeknik Negeri Bali, terintegrasi SINTARA). Istilah resmi di pedoman adalah **Tugas Akhir (TA)** — padanan "skripsi" pada jenjang D3. Dalam naskah selalu pakai istilah "Tugas Akhir" (TA) kecuali pengguna meminta lain.

**Sumber otoritatif:** `references/pedoman-lengkap.md` (teks lengkap 50 halaman, berlabel halaman PDF & halaman cetak) dan PDF asli `references/pedoman-ta-2026-sumber.pdf`. Jika ada konflik antarberkas, teks pedoman asli yang menang. Rujukan "hal." = nomor halaman cetak pedoman (PDF = hal. cetak + 6 untuk bagian isi).

## Peta referensi — baca sebelum menjawab/menulis

| Kebutuhan pengguna | Baca file |
|---|---|
| Syarat TA, prosedur SINTARA, pembimbing, pengajuan/pengubahan judul, ujian komprehensif, bobot & rubrik penilaian, skala nilai | `references/01-ketentuan-umum-dan-prosedur.md` |
| Sistematika 3 pendekatan + penjelasan isi tiap bab/sub-bab (research gap, penelitian terdahulu, hipotesis, populasi/sampel/informan, definisi operasional, analisis data, dll.) | `references/02-sistematika-dan-isi.md` |
| Format fisik & pengetikan: kertas, margin, Arial 12, spasi, indentasi, bab/subbab, nomor halaman, tabel/gambar, kutipan, sampul/judul, abstrak | `references/03-format-penulisan.md` |
| Sitasi dalam teks + 23 jenis sumber & contoh daftar pustaka APA dari pedoman | `references/04-kutipan-dan-daftar-pustaka-apa.md` |
| Form 1–10: template lengkap sampul, halaman judul, pernyataan keaslian, formulir penilaian, surat permohonan data, perpanjangan SK | `references/05-formulir-dan-lampiran.md` |
| Ceklist audit/revisi naskah & format laporan temuan review | `references/06-ceklist-revisi.md` |
| Teks lengkap pedoman per halaman (verifikasi kutipan, nomor halaman) | `references/pedoman-lengkap.md` |
| PDF asli (tata letak formulir, gambar SINTARA, contoh tanda tangan/QR) | `references/pedoman-ta-2026-sumber.pdf` |
| Template markdown siap isi (Form 3, 8, 9, 10; abstrak; kerangka 3 pendekatan) | `templates/` |
| Generator kerangka naskah `.docx` berformat pedoman | `scripts/buat_naskah_docx.py` |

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

1. **Klasifikasikan permintaan:** (a) menulis/menyusun konten; (b) mereview/mengaudit naskah; (c) memformat/mengubah dokumen; (d) sitasi & daftar pustaka; (e) prosedur administrasi SINTARA/formulir; (f) persiapan ujian/penilaian; (g) tanya konsep pedoman.
2. **Tentukan pendekatan penelitian** untuk semua tugas naskah: **kuantitatif**, **kualitatif**, atau **rancangan/desain produk**. Sistematika Bab II–IV berbeda. Jika pengguna belum menyebut, inferensi dari judul/abstrak/isi; bila tetap ambigu, tanyakan atau nyatakan asumsi. Jangan mencampur kerangka.
3. **Muat referensi yang relevan** (tabel di atas) sebelum menjawab detail — jangan andalkan ingatan; nomor halaman & contoh harus akurat.
4. **Kerjakan** sesuai aturan di bawah dan tone yang dipilih.
5. **Parafrase manusiawi:** tulis ulang kalimat kaku/berpola AI menjadi bahasa manusia yang natural (tanpa mengubah data, sitasi, angka, istilah resmi, atau kutipan langsung).
6. **Verifikasi & nilai kepatuhan:** akhiri dengan ceklist singkat bagian yang sudah/belum sesuai, atau daftar "perlu dilengkapi pengguna" — sesuaikan bentuknya dengan tone (mis. tone `format` → tabel/checklist).

## Aturan inti sekilas

**Identitas:** TA = 6 SKS, semester V, syarat lulus D3; syarat pengajuan: lulus MK semester I–IV, IPK ≥ 2,00, administrasi/UKT aktif. Tiga bentuk: riset terapan, projek/kewirausahaan, perancangan/desain produk inovasi terapan. Semua proses via **SINTARA** (`https://sintara.pnb.ac.id`, login `elearning.pnb.ac.id`).

**Struktur naskah:**
- Bagian awal: Sampul (Form 1) → Halaman Judul (Form 2) → Pernyataan Keaslian (Form 3) → Persetujuan & Pengesahan (Form 4, unduh SINTARA) → Prakata → Abstrak ID & EN → Daftar Isi → Daftar Tabel → Daftar Gambar → Daftar Lampiran.
- Bagian utama: Bab I–V (lihat kerangka di bawah).
- Bagian akhir: Daftar Pustaka → Surat Permohonan Pengambilan Data (jika perlu) → Lampiran.

**Kerangka Bab I–V per pendekatan:**

| Bab | Kuantitatif | Kualitatif | Rancangan/Desain Produk |
|---|---|---|---|
| I | 1.1 Latar Belakang Masalah; 1.2 Rumusan Masalah; 1.3 Tujuan Penelitian; 1.4 Manfaat Penelitian | sama | sama |
| II | 2.1 Landasan Teori; 2.2 Kerangka Pemikiran Penelitian; 2.3 Hipotesis Penelitian | 2.1 Landasan Teori; 2.2 Kerangka Pemikiran Penelitian | 2.1 Landasan Teori; 2.2 Kerangka Pemikiran Penelitian |
| III | 3.1 Lokasi; 3.2 Objek; 3.3 Populasi dan Sampel Penelitian; 3.4 Definisi Operasional Variabel Penelitian; 3.5 Jenis dan Sumber Data; 3.6 Metode Pengumpulan Data; 3.7 Metode Analisis Data | 3.1 Lokasi; 3.2 Objek; 3.3 Teknik Penentuan Informan; 3.4 Jenis dan Sumber Data; 3.5 Metode Pengumpulan Data; 3.6 Metode Analisis Data | 3.1 Lokasi; 3.2 Objek; 3.3 Langkah-Langkah dan Bahan/Alat Rancangan atau Desain Produk; 3.4 Jenis dan Sumber Data; 3.5 Metode Pengumpulan Data; 3.6 Metode Analisis Data |
| IV | 4.1 Gambaran Umum Penelitian; 4.2 Hasil Penelitian; 4.3 Pembahasan | 4.1 Gambaran Umum Lokasi Penelitian; 4.2 Hasil Penelitian; 4.3 Pembahasan | 4.1 Gambaran Umum Lokasi Projek; 4.2 Hasil Rancangan/Produk; 4.3 Pembahasan |
| V | 5.1 Simpulan; 5.2 Saran | sama | sama |

**Format baku** (detail di `03`): kertas A4 HVS 70–80 g + sampul hard cover hijau + pembatas doorslag hijau; margin **atas 4 – kiri 4 – bawah 3 – kanan 3 cm**; **Arial 12 pt** (sampul/judul 18 pt, nama/NIM 14 pt, blok institusi 16 pt); **satu muka**; **spasi 2**, abstrak/tabel-gambar/kutipan blok **1 spasi**; paragraf **justify**, **indentasi ketukan ke-7** (±1,27 cm); istilah asing/daerah **italic**; Bab di halaman baru, tengah atas, kapital, angka Romawi (`BAB I`), judul tanpa titik; sub-bab angka Arab bertingkat tanpa titik; halaman awal **romawi kecil bawah tengah**, halaman isi–akhir **angka Arab kanan atas** kecuali halaman bab baru **bawah tengah**; isi Bab I–V **minimal 50 halaman**; judul **tabel di atas** & **gambar di bawah**, rata tengah, kapitalisasi tiap kata kecuali kata penghubung, 1 spasi, nomor per bab (`Tabel 3.1`, `Gambar 4.1`), tabel tidak terpotong; **abstrak** ID & EN, 1 halaman, **≤200 kata**, 1 spasi, tanpa paragraf, tanpa rumus statistik, **kata kunci ≤5 kata**.

**Sitasi & pustaka** (detail di `04`): pedoman menetapkan APA (disebut edisi ke-7), wajib pakai Mendeley/Zotero/EndNote, hanya sumber yang dirujuk. Kutipan langsung <40 kata: tanda kutip + penulis, tahun, halaman (`Anderson (2020:123)` / `(Anderson, 2020:123)`); ≥40 kata: tanpa tanda kutip, blok indentasi 1,2 cm, spasi 1, halaman tetap; tidak langsung: bahasa sendiri, buku wajib halaman, jurnal tidak wajib. 2 penulis naratif `Hasan dan Wijaya (2017)` / parentetis `(Hasan & Wijaya, 2017)`; ≥3 penulis `et al.`; tanpa tahun `(n.d.)`. Ikuti pola contoh daftar pustaka pedoman (23 jenis) secara konsisten; catatan beda gaya APA 7 ada di referensi 04.

**Syarat isi penting** (detail di `02`): latar belakang wajib kondisi ideal vs nyata + **research gap** + data/fakta + variabel + objek/lokasi; teori dari buku ≤5 th (≤10 th jika tidak ada edisi revisi) & jurnal; penelitian terdahulu jurnal bereputasi 5 th terakhir: **≥3** kuantitatif (**tabel mapping**), **≥5** kualitatif/produk (**naratif sistematis**); tiap hipotesis didukung **≥3** penelitian terdahulu; definisi operasional dalam tabel (kuantitatif); kualitatif pakai istilah **informan**; 4.2 Hasil tanpa opini, 4.3 Pembahasan mengaitkan teori & menjawab rumusan masalah; simpulan urut rumusan masalah; saran praktis.

**Proses & ujian** (detail di `01`): bimbingan per bab, **minimal 5 kali ke masing-masing pembimbing** via SINTARA; pembimbing maks 2 (Pembimbing I: dosen tetap Jurusan Administrasi Bisnis PNB min. Lektor; Pembimbing II: dosen Jurusan Administrasi Bisnis PNB min. Asisten Ahli); SK 6 bulan; ujian **75 menit** (15 presentasi, 50 tanya jawab 3 penguji, 10 yudisium), pakaian atasan putih–bawahan gelap–dasi–jas almamater; nilai bimbingan: Proposal 10%, Motivasi 10%, Kreativitas 20%, Disiplin 20%, Metode Pembahasan 40%; nilai penguji: Penyajian Lisan 30%, Isi TA 40%, Kontribusi Hasil 20%, Bahasa Inggris 10%; skor 1–100; skala A 81–100, AB 76–80, B 66–75, BC 61–65, C 56–60, D 41–55, E 1–40; nilai C/tidak lulus boleh mengulang (maks AB bila ulang dari C); gagal 2× → bimbingan intensif 2 bulan, ujian maks 3 bulan berikutnya.

**Formulir:** Form 1 sampul (logo hitam putih), Form 2 halaman judul (logo berwarna + kalimat gelar DIII), Form 3 pernyataan keaslian (bermaterai Rp10.000, sebelum pengesahan), Form 4 & 5 digenerate SINTARA, Form 6 rubrik penilaian penguji, Form 7 judul tabel/gambar, Form 8 surat permohonan pengambilan data (ke Ketua Jurusan), Form 9 rekomendasi perpanjangan SK, Form 10 permohonan perpanjangan SK (ke Direktur). Template lengkap di referensi 05 & `templates/`.

## Tone dan parafrase manusiawi (ringkasan — detail di skill `pilih-tone`)

Tone ditanyakan **lebih dulu** (Langkah 0) lalu diterapkan konsisten. Pilihan:

| Tone | Untuk | Gaya hasil |
|---|---|---|
| `academic` | Isi naskah TA/skripsi, abstrak, pembahasan, jawaban akademik | Baku, objektif, paragraf padu, bersitasi, tanpa klise AI |
| `format` | Audit format, daftar aturan, perbaikan teknis | Ringkas & teknis: tabel/checklist; aturan (hal.) → kondisi → perbaikan |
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

## Aturan kerja saat menulis, mereview, dan membuat dokumen

- **Bahasa naskah (tone `academic`):** Indonesia akademik baku, kalimat efektif, konsisten, hindari bahasa percakapan; istilah asing/daerah *italic*. Isi naskah berupa paragraf naratif padu (bukan daftar bullet). Untuk tone lain, ikuti aturan tone yang dipilih (`pilih-tone`).
- **Jangan mengarang:** data, angka, hasil, nama penulis, judul referensi, DOI/URL, atau kutipan. Bila pengguna belum memberi bahan, gunakan penanda jelas seperti `[data: ...]`, `[sitasi: cari sumber valid]`, atau tulis draf dengan asumsi eksplisit. Ingatkan pengguna memverifikasi setiap referensi.
- **Jangan mengubah nomor/judul sub-bab resmi**; jika konten tidak cocok dengan kerangka, tempatkan di sub-bab terdekat yang benar atau tanyakan.
- **Saat menulis per bab:** cek `02` untuk syarat isi sub-bab tersebut; penuhi semua elemen wajib; jaga kohesi antarparagraf; ingat konteks panjang minimal Bab I–V (≥50 hal. total).
- **Saat mengaudit/mereview:** baca `06-ceklist-revisi.md`; periksa naskah/dokumen pengguna (jika ada file, baca isinya; jangan menebak), lalu sajikan tabel temuan: `Bagian/halaman | Ketentuan pedoman (rujukan hal.) | Kondisi saat ini | Perbaikan | Prioritas`. Kelompokkan: (1) sistematika/isi wajib, (2) sitasi/pustaka, (3) format fisik/tabel/gambar, (4) bahasa/kerapian. Akhiri dengan daftar "Perlu konfirmasi pembimbing" untuk hal ambigu.
- **Bila pedoman ambigu/kontradiktif** — sebutkan kedua sisi + rujukan, sarankan ikuti tabel/contoh pedoman dan konfirmasi ke pembimbing; jangan diam-diam memilih tanpa penjelasan. Kasus yang diketahui:
  - Judul sub-bab disebut "huruf kecil" (hal. 29), tetapi semua contoh memakai Title Case (`1.1 Latar Belakang Masalah`).
  - Pedoman menyebut "APA edisi ke-7" (hal. 31), tetapi contoh daftar pustaka masih memuat kota penerbit, "Diakses dari", "hlm.", Title Case, `[PDF version]`.
  - Tabel sistematika kualitatif/produk memakai penomoran `3.3`–`3.6`, sedangkan uraian teks memakai penomoran generik `3.3`–`3.7` (hal. 18–19 vs 23–26). Ikuti tabel.
  - Form 10 menyebut lampiran "Form 10" untuk surat rekomendasi padahal maksudnya Form 9 (hal. 44 vs hal. 6).
  - Halaman sampul: Form 1 menyebut logo hitam putih; Form 2 logo berwarna.
- **Bedakan "menurut pedoman" vs "saran praktis/turunan"**: beri label bila memberi tips di luar teks pedoman.
- **Membuat dokumen `.docx`:** gunakan `scripts/buat_naskah_docx.py` untuk kerangka naskah baru, atau terapkan aturan format `03` saat membuat/mengubah file. Jangan mengklaim hasil Word sudah 100% sesuai tanpa pemeriksaan; sampaikan apa yang sudah diatur otomatis dan apa yang perlu dicek manual (logo, QR/tanda tangan SINTARA, materai, posisi judul segitiga, update field Daftar Isi).
- **Sebutkan sumber aturan:** sertakan rujukan halaman cetak pedoman, mis. "(Pedoman TA 2026, hal. 30)", saat menjawab pertanyaan aturan atau menulis laporan audit.
- **Parafrase manusiawi wajib:** sebelum menampilkan jawaban/naskah, jalankan putaran akhir parafrase manusiawi sesuai bagian "Tone dan parafrase manusiawi" — jangan pernah menampilkan draf pertama yang masih kaku/berpola AI. Jangan memparafrase kutipan langsung.

## Aset pendukung

### Skill saudara: `pilih-tone` (`../pilih-tone/`)
- `../pilih-tone/SKILL.md` — protokol wajib bertanya tone sebelum mulai + ringkasan aturan.
- `../pilih-tone/references/tone-presets.md` — panduan lengkap tiap tone (academic, format, human, santai, ringkas, custom).
- `../pilih-tone/references/parafrase-manusiawi.md` — teknik, daftar klise AI, contoh sebelum→sesudah, ceklist final parafrase manusiawi.

### `templates/` (markdown siap isi)
- `templates/form-3-pernyataan-keaslian.md`
- `templates/form-8-surat-permohonan-pengambilan-data.md`
- `templates/form-9-rekomendasi-perpanjangan-sk.md`
- `templates/form-10-permohonan-perpanjangan-sk.md`
- `templates/abstrak-id-en.md`
- `templates/kerangka-kuantitatif.md`, `templates/kerangka-kualitatif.md`, `templates/kerangka-produk.md`

### `scripts/buat_naskah_docx.py` — generator kerangka naskah `.docx`

Membuat kerangka naskah lengkap (bagian awal + Bab I–V sesuai pendekatan + Daftar Pustaka + Lampiran) dengan format pedoman: A4, margin 4-4-3-3, Arial 12, spasi 2, judul bab/subbab bernomor, paragraf justify + indentasi baris pertama 1,27 cm, penomoran romawi kecil bawah tengah untuk bagian awal, angka Arab kanan atas untuk isi dengan halaman pertama bab di bawah tengah, serta placeholder isi + pengingat syarat tiap sub-bab. Logo PNB, Form 4/5 SINTARA, materai, dan tata letak judul segitiga tetap diisi/diperiksa manual.

Cara pakai (butuh `python-docx`; `uv` tersedia di mesin ini):

```bash
uv run --with python-docx scripts/buat_naskah_docx.py \
  --pendekatan kuantitatif \
  --judul "PENGARUH ... TERHADAP ..." \
  --nama "Nama Mahasiswa" --nim "2215713xxx" \
  --tahun 2026 --output naskah.docx
```

- `--pendekatan` wajib: `kuantitatif` | `kualitatif` | `produk` (alias `rancangan-produk`).
- `--judul`, `--nama`, `--nim`, `--tahun`, `--output` opsional (default placeholder).
- Jika `uv` tidak ada: `python3 -m pip install python-docx` lalu `python3 scripts/buat_naskah_docx.py ...`.
- Setelah dibuat, buka di Microsoft Word → isi placeholder → sisipkan logo → klik kanan Daftar Isi → *Update Field* (F9) → ganti halaman pengesahan dengan Form 4 dari SINTARA → tempel materai di Form 3 → periksa tata letak.
