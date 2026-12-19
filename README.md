# Pedoman Tugas Akhir (Skripsi) PNB 2026 — AI Skill

Skill AI yang dibuat dari dokumen **`Pedoman TA 2026 - cimeng.pdf`** — *Buku Pedoman Penulisan Tugas Akhir Program Studi Administrasi Bisnis, Jurusan Administrasi Bisnis, Politeknik Negeri Bali, Tahun Akademik 2025/2026* (terintegrasi SINTARA).

> **Catatan istilah:** di pedoman resmi, "skripsi" untuk jenjang D3 disebut **Tugas Akhir (TA)**. Skill ini memakai istilah resmi tersebut di naskah, tetapi deskripsi skill tetap memuat kata "skripsi" agar mudah dipanggil.

- **ID skill:** `pedoman-ta-pnb`
- **Lokasi skill:** [`skills/pedoman-ta-pnb/`](./skills/pedoman-ta-pnb/)
- **Format:** [Agent Skills](https://skills.sh/) (`SKILL.md` + `references/` + `templates/` + `scripts/`) — dapat dipasang di OpenCode, Claude Code, Cursor, Codex, dan agen lain lewat CLI `skills`.

## Instalasi

### Opsi 1 — Lewat CLI `skills` (disarankan, multi-agen)

```bash
# Lihat skill yang tersedia di repo (tanpa memasang)
npx -y skills@latest add ridhotamma/pedoman-skripsi --list

# Pasang interaktif (pilih agen & scope: project/global)
npx -y skills@latest add ridhotamma/pedoman-skripsi

# Pasang global khusus OpenCode, tanpa prompt
npx -y skills@latest add ridhotamma/pedoman-skripsi -g -y -a opencode
```

Setelah terpasang, skill dikelola dengan:

```bash
npx skills list                 # daftar skill terpasang
npx skills update               # perbarui ke versi terbaru dari repo ini
npx skills remove pedoman-ta-pnb
```

### Opsi 2 — OpenCode langsung dari repo (tanpa langkah instalasi)

Repo ini sudah menyertakan [`opencode.jsonc`](./opencode.jsonc) yang mendaftarkan folder `./skills`:

```jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "skills": ["./skills"]
}
```

Clone repo lalu buka OpenCode di dalam folder ini — skill `pedoman-ta-pnb` langsung terdeteksi. Untuk memakainya dari folder kerja lain tanpa instalasi, tambahkan path absolut repo ke `skills` di config global `~/.config/opencode/opencode.jsonc`:

```jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "skills": ["/path/ke/pedoman-skripsi/skills"]
}
```

### Opsi 3 — Salin manual ke folder skill global OpenCode

```bash
git clone https://github.com/ridhotamma/pedoman-skripsi.git
mkdir -p "$HOME/.config/opencode/skills"
cp -R pedoman-skripsi/skills/pedoman-ta-pnb "$HOME/.config/opencode/skills/pedoman-ta-pnb"
```

Setelah terpasang, skill aktif otomatis ketika Anda meminta hal terkait Tugas Akhir/skripsi, atau panggil eksplisit dengan **`@pedoman-ta-pnb`** di prompt.

## Cara memakai

Contoh prompt:

- "Buat kerangka Bab III untuk penelitian kuantitatif dengan judul ..."
- "Review Bab I saya, apakah latar belakangnya sudah memuat research gap? Pakai ceklist pedoman."
- "Cek format tabel dan gambar di naskah saya."
- "Buatkan daftar pustaka APA untuk sumber-sumber ini."
- "Jelaskan prosedur pengajuan judul sampai ujian di SINTARA."
- "Buatkan file .docx kerangka naskah Tugas Akhir saya, pendekatan kualitatif."

### Generator kerangka naskah `.docx`

```bash
uv run --with python-docx skills/pedoman-ta-pnb/scripts/buat_naskah_docx.py \
  --pendekatan kuantitatif \
  --judul "PENGARUH KUALITAS PELAYANAN TERHADAP KEPUASAN PELANGGAN" \
  --nama "Nama Mahasiswa" --nim "2215713001" \
  --tahun 2026 --output naskah.docx
```

- `--pendekatan`: `kuantitatif` | `kualitatif` | `produk` (alias `rancangan-produk`).
- Hasil: kerangka lengkap bagian awal + Bab I–V sesuai sistematika + Daftar Pustaka + Lampiran, dengan A4, margin 4-4-3-3 cm, Arial 12, spasi 2, indentasi baris pertama 1,27 cm, judul bab/sub-bab bernomor, nomor halaman romawi (awal) & Arab (isi; halaman bab baru di bawah tengah), placeholder isi + pengingat syarat tiap sub-bab.
- Setelah dibuka di Word: isi placeholder, sisipkan logo PNB (4×4 cm), perbarui Daftar Isi (klik kanan → *Update Field*/F9), ganti halaman pengesahan dengan Form 4 dari SINTARA, tempel materai Rp10.000 di Form 3, lengkapi daftar tabel/gambar/lampiran & daftar pustaka.
- Tanpa `uv`: `python3 -m pip install python-docx` lalu jalankan dengan `python3`.

## Struktur repo

```text
pedoman-skripsi/
├── opencode.jsonc                    # mendaftarkan ./skills untuk OpenCode (project-local)
├── README.md
├── LICENSE
└── skills/
    └── pedoman-ta-pnb/
        ├── SKILL.md                  # instruksi utama + ringkasan aturan + alur kerja AI
        ├── references/
        │   ├── 01-ketentuan-umum-dan-prosedur.md   # Bab I–III: syarat, SINTARA, pembimbing, ujian, penilaian
        │   ├── 02-sistematika-dan-isi.md            # sistematika 3 pendekatan + isi tiap bab/sub-bab
        │   ├── 03-format-penulisan.md               # kertas, margin, font, spasi, halaman, tabel/gambar, kutipan
        │   ├── 04-kutipan-dan-daftar-pustaka-apa.md # sitasi + 23 jenis sumber & contoh daftar pustaka
        │   ├── 05-formulir-dan-lampiran.md          # Form 1–10 (template lengkap)
        │   ├── 06-ceklist-revisi.md                 # ceklist audit/revisi naskah
        │   ├── pedoman-lengkap.md                   # teks lengkap pedoman per halaman (PDF hal. + hal. cetak)
        │   └── pedoman-ta-2026-sumber.pdf           # salinan PDF asli (50 halaman)
        ├── templates/
        │   ├── abstrak-id-en.md
        │   ├── form-3-pernyataan-keaslian.md
        │   ├── form-8-surat-permohonan-pengambilan-data.md
        │   ├── form-9-rekomendasi-perpanjangan-sk.md
        │   ├── form-10-permohonan-perpanjangan-sk.md
        │   ├── kerangka-kuantitatif.md
        │   ├── kerangka-kualitatif.md
        │   └── kerangka-produk.md
        └── scripts/
            └── buat_naskah_docx.py  # generator kerangka naskah .docx berformat pedoman
```

## Mengedit & menyinkronkan

Saat repo di-clone:

- Jika memakai **Opsi 2** (config `opencode.jsonc`), perubahan di `skills/pedoman-ta-pnb/` langsung terpakai di sesi OpenCode repo ini.
- Jika menyalin manual ke global, sinkronkan ulang setelah mengedit:

```bash
rsync -a --delete skills/pedoman-ta-pnb/ "$HOME/.config/opencode/skills/pedoman-ta-pnb/"
```

- Jika memasang lewat `npx skills add`, jalankan `npx skills update` untuk mengambil versi terbaru setelah push.
- Cek bahwa skill terdaftar di OpenCode:

```bash
opencode api get "/api/skill?location%5Bdirectory%5D=$PWD" | python3 -c "import sys,json; [print(s['id'], '|', s['name'], '|', s['path']) for s in json.load(sys.stdin)['data']]"
```

## Catatan penting tentang isi pedoman

Pedoman ini untuk **jenjang D3 Administrasi Bisnis PNB (Tugas Akhir, 6 SKS, semester V)**, bukan pedoman skripsi S1. Beberapa bagian pedoman ambigu/kontradiktif dan sudah ditandai di skill agar AI tidak diam-diam memilih salah satu:

1. Judul sub-bab disebut ditulis "dengan huruf kecil" (hal. 29), tetapi semua contoh memakai Title Case (`1.1 Latar Belakang Masalah`).
2. Pedoman menyebut "APA edisi ke-7" (hal. 31), tetapi contoh daftar pustaka masih bergaya lama/adaptasi Indonesia (kota penerbit, "Diakses dari", "hlm.", `[PDF version]`).
3. Tabel sistematika kualitatif/produk memakai penomoran `3.3`–`3.6`, sedangkan uraian teks memakai penomoran generik `3.3`–`3.7` (hal. 18–19 vs 23–26) — naskah mengikuti tabel.
4. Form 10 (hal. 44) menyebut lampiran "Form 10" untuk surat rekomendasi, padahal menurut butir 2.8 (hal. 6) surat rekomendasi adalah **Form 9**.
5. Logo sampul: Form 1 hitam putih; Form 2 (halaman judul) berwarna.

Untuk hal-hal di atas, ikuti contoh/tabel pedoman dan konfirmasikan ke dosen pembimbing. Teks lengkap pedoman tetap tersedia di `skills/pedoman-ta-pnb/references/pedoman-lengkap.md` dan PDF asli `skills/pedoman-ta-pnb/references/pedoman-ta-2026-sumber.pdf`.

## Lisensi

[MIT](./LICENSE) — bebas dipakai, diubah, dan dibagikan dengan mencantumkan atribusi.
