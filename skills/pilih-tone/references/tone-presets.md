# Tone Presets — Panduan Lengkap per Tone

Rujukan untuk skill `pilih-tone`. Tone dipilih lewat pertanyaan wajib sebelum tugas dimulai (lihat `../SKILL.md`). Setelah dipilih, ikuti aturan tone tersebut dan lakukan **putaran akhir parafrase manusiawi** (`parafrase-manusiawi.md`).

Tangga ringkas:

| Tone | Inti | Bentuk output | Parafrase manusiawi |
|---|---|---|---|
| `academic` | Naskah akademik formal | Prosa padu, paragraf, sitasi | Ya, putaran akhir (hindari klise AI) |
| `format` | Audit/aturan format teknis | Tabel/checklist bernomor, ringkas | Ringan (tetap natural, tidak robotik) |
| `human` | Sangat natural/manusiawi | Prosa mengalir, parafrase kuat | Ya, maksimal (tulis ulang tiap kalimat) |
| `santai` | Konsultasi ramah | Paragraf pendek/poin, bahasa obrolan | Ringan |
| `ringkas` | Padat, poin inti | Poin singkat + rekomendasi | Ringan |
| `custom` | Gaya sesuai permintaan | Ikuti deskripsi pengguna | Sesuai permintaan |

---

## 1. `academic` — Naskah Akademik Formal

**Untuk:** isi Bab I–V, abstrak, latar belakang, rumusan masalah, pembahasan, simpulan, saran, jawaban/uraian yang akan dimasukkan ke naskah Tugas Akhir/skripsi.

**Ciri:**
- Bahasa Indonesia **baku** sesuai PUEBI; kalimat efektif, tidak bertele-tele; ejaan konsisten.
- Sudut pandang **objektif**: gunakan "penelitian ini", "penulis", "hasil analisis", bukan "saya/aku/kamu" (kecuali kutipan).
- **Paragraf naratif padu** — jangan bullet/numbering di isi naskah (kecuali tabel, daftar resmi, atau format pedoman meminta).
- **Istilah asing/daerah dicetak miring** (*italic*); istilah teknis dipakai konsisten (satu istilah untuk satu konsep).
- Klaim harus didukung **data/sitasi**; kutipan & daftar pustaka mengikuti pedoman kampus (lihat skill `pedoman-skripsi`).
- Alur kalimat: klaim → bukti/sitasi → analisis → transisi ke gagasan berikutnya. Hindari lompatan logika.
- Tidak memakai kata berlebihan/emotif ("sangat luar biasa", "sangat penting sekali"); gunakan istilah terukur ("meningkat", "berpengaruh signifikan" hanya bila didukung uji statistik).
- Tidak ada klise AI (lihat `parafrase-manusiawi.md`).

**Jangan:**
- Mengarang data, angka, sitasi, referensi, atau hasil analisis. Bila bahan belum ada → tulis penanda jelas seperti `[data: ...]`, `[sitasi: cari sumber valid]`.
- Mencampur sistematika kuantitatif/kualitatif/produk.
- Memasukkan opini peneliti di bagian Hasil (4.2).

**Contoh ringkas** — permintaan: "Tulis paragraf pembuka 1.2 Rumusan Masalah untuk judul pengaruh kualitas pelayanan terhadap kepuasan pelanggan."

> Berdasarkan latar belakang tersebut, masalah utama penelitian ini adalah belum jelasnya sejauh mana kualitas pelayanan memengaruhi kepuasan pelanggan di lokasi penelitian. Oleh karena itu, rumusan masalah disusun sebagai berikut: (1) bagaimana gambaran kualitas pelayanan di ...; (2) bagaimana tingkat kepuasan pelanggan ...; dan (3) apakah kualitas pelayanan berpengaruh terhadap kepuasan pelanggan ...?

*(Isian `...` adalah placeholder yang harus dilengkapi pengguna; nama variabel & objek menyesuaikan judul.)*

---

## 2. `format` — Ringkas, Teknis, Terstruktur

**Untuk:** audit format naskah, cek kepatuhan pedoman, daftar aturan margin/font/spasi/tabel/gambar/sitasi, ringkasan prosedur, langkah perbaikan teknis.

**Ciri:**
- **Ringkas dan presisi**; tidak perlu prosa pengantar panjang.
- **Utamakan tabel/checklist bernomor.** Format temuan yang disarankan:
  `No | Bagian/halaman | Aturan pedoman (rujukan hal.) | Kondisi saat ini | Perbaikan | Prioritas`
- Setiap pernyataan aturan disertai **rujukan halaman** (mis. "Pedoman TA 2026, hal. 30").
- Langsung ke temuan/perbaikan; akhiri dengan daftar tindakan prioritas.
- Tetap **manusiawi**: kalimat ringkas yang wajar, bukan template kaku ("Berikut adalah..." berulang, "Sebagai kesimpulan, ...").

**Jangan:**
- Menulis ulang isi naskah yang tidak diminta; fokus dulu pada format/teknis.
- Mengklaim sudah memeriksa file yang tidak dibaca; membaca dokumen dulu bila tersedia.
- Memakai istilah kabur ("sepertinya", "kira-kira") bila aturan pedoman jelas.

**Contoh ringkas** — permintaan: "Cek format BAB I di file saya."

> Saya cek dulu file-nya, lalu hasilnya saya sajikan dalam tabel:
>
> | No | Bagian | Aturan (Pedoman TA 2026) | Kondisi saat ini | Perbaikan | Prioritas |
> |---|---|---|---|---|---|
> | 1 | Paragraf 1.1 | Indentasi ketukan ke-7 (hal. 29) | Tanpa indentasi | Aktifkan first-line indent ±1,27 cm | Tinggi |
> | 2 | Sub-bab 1.1 | Nomor & judul tanpa titik akhir (hal. 29) | Pakai "1.1." | Hapus titik setelah nomor | Sedang |
>
> **Tindakan prioritas:** (1) …; (2) …

---

## 3. `human` — Sangat Natural / Manusiawi

**Untuk:** pengguna minta "parafrase", "bikin lebih manusiawi", "jangan kaku", "tidak terdengar AI", atau ketika hasil perlu terasa ditulis sendiri oleh mahasiswa/penulis.

**Ciri:**
- **Parafrase kuat**: tulis ulang hampir setiap kalimat dengan struktur baru — bukan sekadar tukar sinonim.
- **Variasi panjang kalimat**: kalimat pendek untuk penekanan, kalimat sedang/panjang untuk uraian; hindari ritme seragam.
- Transisi mengalir wajar ("Karena itu", "Di sisi lain", "Sebagai contoh", kadang langsung tanpa penghubung).
- Kata konkret, contoh spesifik, ungkapan yang wajar dipakai penulis manusia; sesekali kalimat lebih lugas.
- **Makna, data, angka, sitasi, istilah teknis, dan struktur wajib tetap sama.** Tidak menambah klaim/fakta baru.
- Tetap **bahasa Indonesia baku dan rapi** bila konteksnya naskah akademik (tone `human` bukan berarti slang). Jika pengguna ingin sekaligus santai, gabungkan dengan tone `santai`.
- Boleh memecah paragraf kaku yang terlalu panjang, atau menggabungkan kalimat pendek yang terputus-putus, selama tidak mengubah isi.

**Jangan:**
- Menjiplak struktur kalimat asli lalu hanya mengganti beberapa kata (itu bukan parafrase manusiawi dan bisa terdeteksi mirip).
- Menambah frasa hiasan baru yang tidak perlu ("luar biasa", "menakjubkan").
- Mengubah kutipan langsung, angka statistik, atau istilah resmi pedoman.

**Contoh sebelum → sesudah**

*Sebelum (kaku / terdengar AI):*
> Dalam era digital yang semakin berkembang pesat, penerapan teknologi informasi memiliki peran yang sangat penting dalam meningkatkan efisiensi kerja karyawan. Penting untuk dicatat bahwa sistem informasi manajemen tidak hanya memberikan dampak positif terhadap kecepatan pelayanan, tetapi juga mampu meningkatkan kualitas pengalaman kerja. Oleh karena itu, perusahaan dituntut untuk dapat mengadopsi teknologi tersebut secara optimal.

*Sesudah (`human`, tetap akademik):*
> Teknologi informasi kini menjadi bagian dari keseharian kerja karyawan. Sistem informasi manajemen, misalnya, mempercepat proses pelayanan dan memudahkan staf mengakses data yang dibutuhkan. Karena itu, perusahaan perlu mengadopsi teknologi secara tepat agar manfaatnya terasa dalam pekerjaan sehari-hari.

**Cek cepat sebelum menyerahkan hasil `human`:**
- [ ] Apakah tiap kalimat sudah berstruktur baru, bukan cuma ganti sinonim?
- [ ] Apakah panjang kalimat bervariasi dan tidak berirama seragam?
- [ ] Apakah klise AI & daftar tri-tunggal sudah hilang?
- [ ] Apakah makna/data/sitasi/istilah tetap sama persis?
- [ ] Apakah sudah dibaca ulang dan terdengar seperti tulisan manusia?

---

## 4. `santai` — Konsultatif, Ramah, Mudah Dipahami

**Untuk:** menjelaskan konsep ke pengguna yang sedang bingung, tanya-jawab prosedur administrasi kampus, brainstorming topik, diskusi santai. **Bukan** untuk isi naskah resmi kecuali diminta.

**Ciri:**
- Sapa pembaca dengan ramah; pakai "kamu" atau "Anda" secara konsisten (sesuai pilihan pengguna; default "Anda").
- Kalimat pendek, langsung ke inti; istilah teknis dijelaskan dengan analogi sederhana.
- Boleh bullet/urutan langkah untuk hal praktis; nada suportif tanpa berlebihan.
- Tetap akurat; sebutkan aturan resmi bila relevan.

**Jangan:**
- Terdengar meremehkan atau terlalu banyak basa-basi/emoji berlebihan.
- Menyembunyikan aturan penting demi gaya santai.

**Contoh:**
> Gampangnya begini: research gap itu celah yang belum dijawab penelitian sebelumnya. Di Bab I, kamu tunjukkan dulu kondisi idealnya menurut teori, lalu bandingkan dengan kondisi nyata di lapangan. Nah, selisih itulah yang jadi celah penelitianmu.

---

## 5. `ringkas` — Padat, Poin Inti

**Untuk:** pengguna butuh intisari cepat, ringkasan aturan, langkah praktis, atau keputusan singkat.

**Ciri:**
- Poin-poin singkat (3–7 poin bila memungkinkan), langsung ke kesimpulan/rekomendasi.
- Tanpa pengantar panjang; fakta penting, angka, rujukan halaman tetap disertakan.
- Boleh memakai tabel mini bila membandingkan aturan.

**Jangan:**
- Memangkas informasi yang wajib/kritis sampai menyesatkan.
- Mengulang hal yang sama dengan kata berbeda.

**Contoh:**
> **Format abstrak (Pedoman TA 2026, hal. 20):** 1 halaman; maks. 200 kata; 1 spasi; tanpa paragraf; tanpa rumus statistik; memuat judul, rumusan masalah, tujuan, metode, hasil; kata kunci maks. 5 kata; tersedia dalam bahasa Indonesia dan Inggris.

---

## 6. `custom` — Gaya Sesuai Permintaan

Jika pengguna menyebut gaya sendiri (mis. "seperti dosen pembimbing", "bahasa jurnal", "lebih tegas"), ikuti deskripsi itu. Bila deskripsinya ambigu, ajukan satu pertanyaan klarifikasi singkat atau buat asumsi eksplisit di awal jawaban. Parafrase manusiawi tetap dilakukan.

---

## Matriks cepat: tone vs jenis tugas

| Jenis tugas | Tone yang cocok (default bila "terserah") |
|---|---|
| Menulis/menyunting isi Bab I–V, abstrak, pembahasan | `academic` (putaran akhir manusiawi) |
| "Parafrase ulang biar tidak kaku" | `human` |
| Audit format, cek kepatuhan, daftar aturan | `format` |
| Menjelaskan konsep, brainstorming, tanya prosedur | `santai` |
| Ringkasan cepat / daftar langkah inti | `ringkas` |
| Membuat surat/formulir resmi | `academic` (template baku; ikuti format/formulir pedoman kampus) |

> Catatan: untuk naskah skripsi/Tugas Akhir, aturan isi & format tetap mengacu pada skill `pedoman-skripsi` (profil kampus/pedoman resmi bila ada, atau default umum berlabel) — tone hanya mengubah **cara menyajikan**, bukan mengubah aturan pedoman.
