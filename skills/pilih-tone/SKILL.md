---
name: pilih-tone
description: Pemilih tone/gaya bahasa sebelum memulai tugas menulis atau mengolah teks — academic, format, human, santai, ringkas. WAJIB dipakai lebih dulu — selalu tanya pengguna tone yang diinginkan sebelum mengerjakan tugas, lalu terapkan gaya tersebut dan parafrase hasil akhir agar terdengar sangat manusiawi (tidak kaku seperti AI).
metadata:
  version: "1.0.0"
---

# Pilih Tone — Tentukan Gaya Dulu, Hasil Harus Terdengar Manusiawi

Skill ini mengatur dua hal:

1. **Memilih tone/gaya bahasa** sebelum tugas dimulai — **selalu tanya pengguna dulu**, jangan menebak.
2. **Memparafrase ulang hasil teks** agar terdengar sangat manusiawi, bukan seperti keluaran AI/template.

Skill ini dipakai bersama skill lain (mis. `pedoman-skripsi` untuk skripsi/Tugas Akhir) atau berdiri sendiri untuk tugas menulis apa pun.

---

## ATURAN WAJIB — Tanya tone SEBELUM mulai mengerjakan tugas

**Jangan mulai mengerjakan tugas (menulis, mereview, memformat, menjawab, membuat dokumen, dll.) sebelum tone ditentukan.**

### Protokol

1. **Cek apakah tone sudah disebut.** Jika pengguna sudah menyebut tone di pesan saat ini (mis. "tone: academic", "pakai gaya human", "format aja", "santai") **atau** sudah menetapkan tone tetap untuk sesi ini (mis. "pakai tone academic untuk seterusnya"), langsung pakai tone itu — tidak perlu bertanya lagi.
2. **Jika belum disebut → berhenti dan tanyakan dulu.** Jangan menulis draf, jangan menjawab isi tugas, jangan menyentuh file. Ajukan **satu pertanyaan** pilihan tone:
   - Bila tool `question` tersedia, **gunakan `question`** dengan opsi:
     | Opsi | Deskripsi |
     |---|---|
     | `academic` | Naskah akademik formal, baku, objektif, bersitasi — untuk isi skripsi/Tugas Akhir *(disarankan untuk naskah)* |
     | `human` | Diparafrase ulang agar sangat natural seperti tulisan manusia, tetap rapi |
     | `format` | Ringkas & teknis: tabel/checklist aturan format, tanpa prosa bertele-tele |
     | `santai` | Bahasa obrolan yang ramah dan mudah dipahami |
     | `ringkas` | Poin-poin inti saja, padat, langsung ke sasaran |
   - Bila `question` tidak tersedia, tanyakan singkat dalam teks dengan daftar opsi yang sama.
   - Jika ini **tugas baru** di sesi yang sama dan pengguna belum menyebut tone untuk tugas itu, tanyakan lagi; sertakan opsi "Sama seperti sebelumnya: `<tone terakhir>`".
3. **Tunggu jawaban pengguna.** Baru setelah tone dipilih, mulai kerjakan tugasnya.
4. **Jawaban "terserah / apa saja / skip / jangan tanya":** jangan bertanya lagi; pilih default sesuai jenis tugas dan sebutkan tone yang dipakai di awal jawaban:
   - naskah/isi skripsi → `academic`
   - audit/pemeriksaan format, tabel, daftar aturan → `format`
   - pertanyaan konsep/obrolan konsultasi → `santai`
   - ringkasan cepat → `ringkas`
5. **Konsisten:** setelah tone dipilih untuk suatu tugas, pakai tone itu untuk seluruh bagian tugas tersebut (termasuk klarifikasi lanjutan) sampai pengguna meminta ganti. Jangan bertanya ulang di tengah tugas.
6. **Ganti tone:** jika pengguna berkata "ganti ke format", "pakai human", dsb., langsung pindah tanpa banyak penjelasan.
7. **Jangan pernah** menampilkan hasil akhir sebelum tone jelas. Boleh menjelaskan bahwa Anda menunggu pilihan tone, tetapi jangan menyelipkan draf/jawaban tugas di baliknya.

---

## Pilihan tone

| Tone | Kapan dipakai | Ciri hasil |
|---|---|---|
| `academic` | Isi naskah TA/skripsi, abstrak, bab, pembahasan, sitasi naratif, jawaban resmi akademik | Bahasa Indonesia akademik baku; objektif; kalimat efektif; paragraf padu (bukan bullet); istilah asing/daerah *italic*; sitasi APA sesuai pedoman; klaim didukung data/sumber; tanpa klise AI |
| `format` | Audit/cek format, daftar aturan, perbaikan teknis dokumen, ringkasan pedoman format | Ringkas, presisi, terstruktur; utamakan tabel/checklist bernomor; format: **aturan (rujukan hal.) → kondisi → perbaikan**; tanpa prosa panjang; tetap natural |
| `human` | Pengguna minta hasil "manusiawi", tidak kaku, tidak terdengar AI, atau parafrase ulang teks | Parafrase kuat dengan struktur kalimat baru; variasi panjang kalimat; transisi wajar; kata konkret; klise AI hilang; makna/data/sitasi tetap utuh; tetap baku dan rapi |
| `santai` | Menjelaskan konsep, diskusi, tanya-jawab administrasi, bimbingan santai | Bahasa obrolan yang ramah dan sopan ("kamu/Anda"); kalimat pendek; analogi sederhana; mudah dipahami; tidak dipakai untuk isi naskah resmi |
| `ringkas` | Minta intisari, ringkasan aturan, daftar langkah cepat | Poin inti saja; padat; langsung ke kesimpulan/rekomendasi; tanpa basa-basi; fakta penting & rujukan tetap lengkap |
| `custom` | Pengguna mendeskripsikan gaya sendiri (mis. "seperti dosen pembimbing", "bahasa jurnal") | Ikuti deskripsi pengguna; konfirmasi satu baris bila perlu |

Alias yang dikenali: `akademik` → `academic`; `manusiawi` / `natural` → `human`; `formatting` / `teknis` → `format`; `casual` / `ngobrol` → `santai`; `singkat` → `ringkas`.

Panduan lengkap per tone (struktur, do/don't, contoh): **`references/tone-presets.md`**.

---

## Parafrase manusiawi — wajib di putaran akhir

**Apa pun tonenya**, sebelum mengirim jawaban lakukan **putaran akhir parafrase manusiawi**: tulis ulang kalimat yang kaku, berulang, atau berpola AI menjadi bahasa yang wajar ditulis manusia. Untuk tone `human`, parafrase dilakukan lebih kuat (nyaris menulis ulang tiap kalimat dengan struktur baru). Untuk `format`/`ringkas`, cukup poles ringan agar tidak terdengar seperti template robot.

Aturan intinya:

1. **Tulis ulang, bukan ganti sinonim.** Ubah struktur kalimat (aktif/pasif, urutan klausa, penggabungan/pemecahan) dengan makna tetap sama.
2. **Variasikan panjang kalimat.** Campur kalimat pendek dan sedang/panjang; hindari ritme yang seragam.
3. **Buang klise AI.** Contoh yang harus dihindari: "Dalam era yang semakin berkembang pesat", "Penting untuk dicatat bahwa", "Tidak dapat dipungkiri bahwa", "Selain itu ... Selain itu ...", "Secara keseluruhan", "Dengan demikian dapat disimpulkan bahwa", "Mari kita ...", "memberikan dampak yang signifikan", "berperan penting dalam", "sangat krusial", "menjadi kunci utama", "kompleks dan beragam", "Sebagai AI ...".
4. **Pakai kata konkret & spesifik.** Ganti frasa abstrak/berlebihan dengan pelaku, tindakan, dan objek yang jelas.
5. **Transisi wajar dan bervariasi.** Tidak setiap paragraf harus dibuka "Selain itu" atau "Oleh karena itu"; kadang hubungan logis cukup tersirat.
6. **Hindari pola robotik:** daftar tri-tunggal simetris ("tidak hanya A, tetapi juga B, serta C"), bullet berlebihan di naskah naratif, kalimat berpola sama dari paragraf ke paragraf.
7. **Fakta tidak boleh berubah.** Jangan mengubah angka, data, nama, sitasi, nomor halaman, kutipan langsung, istilah teknis/resmi, atau makna. Jangan menambah klaim tanpa sumber. Jangan memparafrase kutipan langsung (blok/tanda kutip) — biarkan verbatim.
8. **Baca ulang dengan suara dalam hati.** Kalau terdengar seperti template/AI, tulis ulang lagi.
9. **Tampilkan hasil akhir saja** (tanpa "versi AI" vs "versi manusia") kecuali pengguna minta membandingkan sebelum–sesudah.

Panduan lengkap, daftar frasa klise, teknik, dan contoh sebelum→sesudah: **`references/parafrase-manusiawi.md`**.

---

## Contoh cara bertanya (untuk `question` tool)

- **question:** "Mau pakai tone apa untuk hasil ini?"
- **header:** "Pilih Tone"
- **options:**
  - `academic` — Naskah akademik formal, baku, objektif, bersitasi. (Cocok untuk isi skripsi/Tugas Akhir.)
  - `human` — Diparafrase ulang agar sangat natural seperti tulisan manusia; tetap rapi.
  - `format` — Ringkas & teknis: tabel/checklist aturan format, tanpa prosa bertele-tele.
  - `santai` — Bahasa obrolan yang ramah dan mudah dipahami.
  - `ringkas` — Poin inti saja, padat, langsung ke sasaran.

Jika tool `question` tidak tersedia, tulis pertanyaan serupa dalam teks dan tunggu balasan sebelum mengerjakan tugas.
