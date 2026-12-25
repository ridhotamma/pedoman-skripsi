# Pedoman Skripsi Lintas Kampus + Pilih Tone — AI Skills

Dua skill [Agent Skills](https://skills.sh/) dalam repo ini:

| Skill | Fungsi |
|---|---|
| `pedoman-skripsi` | Panduan skripsi/Tugas Akhir **untuk semua kampus dan jurusan** (D3/D4/S1/S2): sistematika kuantitatif/kualitatif/rancangan desain produk, Bab I–V, abstrak, tabel & gambar, sitasi APA, administrasi, bimbingan, sidang/ujian, dan penilaian. Inti skill agnostik kampus; aturan kampus dimuat lewat **profil kampus** atau pedoman dari pengguna. Sudah termasuk profil bawaan **PNB D3 Administrasi Bisnis 2026** (lengkap dengan referensi, Form 1–10, PDF pedoman, template, dan generator `.docx`). |
| `pilih-tone` | Selalu menanyakan tone sebelum tugas dimulai: `academic` \| `format` \| `human` \| `santai` \| `ringkas`. Hasil diparafrase agar terdengar manusiawi. |

## Cara kerja lintas kampus

1. **Profil kampus** (jika ada) — aturan resmi kampus/prodi dari pedoman yang dimuat. Profil bawaan saat ini: `pnb-administrasi-bisnis-2026`.
2. **Pedoman dari pengguna** — kirim/lampirkan pedoman kampus Anda; agent membacanya dan bisa merangkumnya menjadi profil baru.
3. **Default umum** — dipakai bila belum ada profil/pedoman; **selalu diberi label** bahwa nilainya perlu diverifikasi ke kampus/pembimbing dan bukan aturan resmi kampus tertentu.

Tidak ada aturan PNB yang dipakai untuk kampus lain.

## Instalasi

```bash
# lihat skill di repo
npx -y skills@latest add ridhotamma/pedoman-skripsi --list

# pasang interaktif
npx -y skills@latest add ridhotamma/pedoman-skripsi

# pasang global untuk OpenCode
npx -y skills@latest add ridhotamma/pedoman-skripsi -g -y -a opencode
```

Atau clone repo lalu buka OpenCode di foldernya — `opencode.jsonc` sudah mendaftarkan `./skills` sehingga kedua skill langsung aktif. Manual global: salin seluruh folder `skills/pedoman-skripsi` (termasuk `profiles/`) dan `skills/pilih-tone` ke `~/.config/opencode/skills/`.

Update/hapus: `npx skills update` · `npx skills remove pedoman-skripsi pilih-tone`.

## Pemakaian

Sebut `@pedoman-skripsi` / `@pilih-tone`, atau langsung minta bantuannya. Agent akan menanyakan tone dulu sebelum mulai.

```text
Pakai tone academic: tulis paragraf 1.1 Latar Belakang Masalah untuk skripsi prodi Manajemen, Universitas Contoh. Ini pedoman kampus saya: (lampirkan PDF).
Tone format: audit format tabel dan gambar di naskah saya. Saya dari kampus X, prodi Y.
Pakai profil PNB: tulis Bab III pendekatan kuantitatif untuk judul ...
Tone human: parafrase ulang paragraf ini agar tidak kaku dan tidak terdengar AI.
```

Tone: `academic`, `format`, `human`, `santai`, `ringkas` (plus `custom`). Sebutkan tone di pesan agar tidak ditanya lagi.

Jika kampus/prodi Anda belum punya profil dan belum ada pedoman, agent memakai **default umum** berlabel. Untuk membuat profil kampus baru, ikuti `skills/pedoman-skripsi/templates/profil-kampus.md` dan `skills/pedoman-skripsi/references/00-profil-kampus-dan-alur-kerja.md`.

## Profil bawaan: PNB 2026

`skills/pedoman-skripsi/profiles/pnb-administrasi-bisnis-2026/` berlaku **hanya** untuk Politeknik Negeri Bali, D3 Administrasi Bisnis, Pedoman TA 2026 (SINTARA). Isinya:

- `PROFIL.md` — ringkasan aturan inti, peta referensi, dan ambiguitas yang diketahui.
- `profil.json` — identitas & parameter format untuk generator `.docx`.
- `references/` — ketentuan umum & prosedur SINTARA, sistematika & isi, format, sitasi, formulir & lampiran, ceklist revisi, teks lengkap pedoman, PDF asli.
- `templates/` — Form 3, 8, 9, 10 dan kerangka 3 pendekatan versi PNB.

## Generator kerangka `.docx`

```bash
# Mode generik: isi identitas kampus lewat flag (tanpa flag = placeholder)
uv run --with python-docx skills/pedoman-skripsi/scripts/buat_naskah_docx.py \
  --pendekatan kuantitatif --judul "JUDUL" \
  --nama "Nama" --nim "12345" --tahun 2026 \
  --kampus "Nama Kampus" --prodi "Nama Prodi" --kota "Kota" --gelar "Sarjana (S1)" \
  --output naskah.docx

# Mode profil PNB 2026
uv run --with python-docx skills/pedoman-skripsi/scripts/buat_naskah_docx.py \
  --profil pnb-administrasi-bisnis-2026 \
  --pendekatan kuantitatif --judul "JUDUL" \
  --nama "Nama" --nim "2215713xxx" --tahun 2026 --output naskah.docx
```

- `--pendekatan`: `kuantitatif` | `kualitatif` | `produk` (alias `rancangan-produk`).
- `--profil` menerima id bawaan, alias (mis. `pnb`), folder profil, atau path file `profil.json`. Tanpa `--profil`, script memakai default umum dengan placeholder identitas.
- Flag identitas `--kampus`, `--prodi`, `--jurusan`, `--kota`, `--gelar` menimpa nilai dari profil.
- Setelah dibuka di Word: isi placeholder, sisipkan logo kampus, perbarui Daftar Isi (F9), ganti halaman pengesahan dengan format resmi kampus (bagi PNB: Form 4 dari SINTARA), tempel materai bila diwajibkan, lalu periksa tata letak.

## Struktur

```text
skills/
├── pedoman-skripsi/
│   ├── SKILL.md                    # inti lintas kampus
│   ├── references/                 # 00 profil kampus, 01 sistematika, 02 format,
│   │                               # 03 sitasi APA, 04 administrasi, 05 ceklist
│   ├── templates/                  # abstrak, kerangka 3 pendekatan, pernyataan keaslian,
│   │                               # surat pengambilan data, kerangka profil kampus
│   ├── scripts/buat_naskah_docx.py # generator .docx berbasis profil/default umum
│   └── profiles/
│       └── pnb-administrasi-bisnis-2026/  # profil opsional PNB 2026 (bukan default)
│           ├── PROFIL.md, profil.json
│           ├── references/         # referensi PNB lengkap + pedoman-lengkap.md + PDF
│           └── templates/          # Form 3/8/9/10 + kerangka PNB
└── pilih-tone/                     # SKILL.md, references/tone-presets.md, parafrase-manusiawi.md
opencode.jsonc                      # mendaftarkan ./skills untuk OpenCode
AGENTS.md                           # aturan repo: tanya tone dulu + pakai profil kampus
```

## Lisensi

MIT
