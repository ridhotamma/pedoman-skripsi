# Pedoman TA PNB 2026 + Pilih Tone — AI Skills

Dua skill [Agent Skills](https://skills.sh/) dalam repo ini:

| Skill | Fungsi |
|---|---|
| `pedoman-ta-pnb` | Pedoman resmi Tugas Akhir (skripsi) D3 Administrasi Bisnis, Politeknik Negeri Bali — *Pedoman TA 2026* (SINTARA): sistematika, format, sitasi APA, formulir, ujian. Dilengkapi template & generator `.docx`. |
| `pilih-tone` | Selalu menanyakan tone sebelum tugas dimulai: `academic` \| `format` \| `human` \| `santai` \| `ringkas`. Hasil diparafrase agar terdengar manusiawi. |

## Instalasi

```bash
# lihat skill di repo
npx -y skills@latest add ridhotamma/pedoman-skripsi --list

# pasang interaktif
npx -y skills@latest add ridhotamma/pedoman-skripsi

# pasang global untuk OpenCode
npx -y skills@latest add ridhotamma/pedoman-skripsi -g -y -a opencode
```

Atau clone repo lalu buka OpenCode di foldernya — `opencode.jsonc` sudah mendaftarkan `./skills` sehingga kedua skill langsung aktif. Manual global: salin `skills/pedoman-ta-pnb` dan `skills/pilih-tone` ke `~/.config/opencode/skills/`.

Update/hapus: `npx skills update` · `npx skills remove pedoman-ta-pnb pilih-tone`.

## Pemakaian

Sebut `@pedoman-ta-pnb` / `@pilih-tone`, atau langsung minta bantuannya. Agent akan menanyakan tone dulu sebelum mulai.

```text
Pakai tone academic: tulis paragraf 1.1 Latar Belakang Masalah untuk judul ...
Tone human: parafrase ulang paragraf ini agar tidak kaku dan tidak terdengar AI.
Tone format: audit format tabel dan gambar di naskah saya.
```

Tone: `academic`, `format`, `human`, `santai`, `ringkas` (plus `custom`). Sebutkan tone di pesan agar tidak ditanya lagi.

## Generator kerangka `.docx`

```bash
uv run --with python-docx skills/pedoman-ta-pnb/scripts/buat_naskah_docx.py \
  --pendekatan kuantitatif --judul "JUDUL" \
  --nama "Nama" --nim "2215713xxx" --tahun 2026 --output naskah.docx
```

`--pendekatan`: `kuantitatif` | `kualitatif` | `produk`. Setelah dibuka di Word: isi placeholder, sisipkan logo PNB, perbarui Daftar Isi (F9), sisipkan Form 4 dari SINTARA, tempel materai.

## Struktur

```text
skills/
├── pedoman-ta-pnb/   # SKILL.md, references/, templates/, scripts/buat_naskah_docx.py
└── pilih-tone/       # SKILL.md, references/tone-presets.md, parafrase-manusiawi.md
opencode.jsonc        # mendaftarkan ./skills untuk OpenCode
AGENTS.md             # aturan: tanya tone dulu + parafrase manusiawi
```

## Lisensi

MIT
