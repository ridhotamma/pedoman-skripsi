# Template Profil Kampus

Gunakan template ini untuk membuat profil kampus baru di `profiles/<slug>/`. Lihat `references/00-profil-kampus-dan-alur-kerja.md` untuk aturan prioritas dan validasi. Profil hanya berlaku untuk kampus/prodi yang tercantum.

## 1. PROFIL.md

```markdown
# Profil Kampus — {{NAMA_KAMPUS}}, {{PRODI}}, {{JENJANG}}

> **Cakupan:** profil ini hanya berlaku untuk {{NAMA_KAMPUS}} — {{FAKULTAS/JURUSAN}}, Program Studi {{PRODI}}, jenjang {{JENJANG}}, berdasarkan {{JUDUL_PEDOMAN}} ({{TAHUN/VERSI}}). Bukan aturan untuk kampus lain.

## Identitas

- **Kampus:** {{NAMA_KAMPUS}}
- **Fakultas/Jurusan:** {{FAKULTAS_JURUSAN}}
- **Program Studi:** {{PRODI}}
- **Jenjang:** {{JENJANG}}
- **Istilah resmi karya akhir:** {{SKRIPSI/TUGAS_AKHIR/...}}
- **Sistem informasi:** {{NAMA_SISTEM}} ({{URL}})
- **Sumber resmi:** {{JUDUL_PEDOMAN}}, {{TAHUN}}, {{TAUTAN/FILE}}, diakses {{TANGGAL}}

## Peta referensi

| Topik | File | Halaman/butir sumber |
|---|---|---|
| Ketentuan umum & prosedur | `references/...` | hal. ... |
| Sistematika & isi | `references/...` | hal. ... |
| Format penulisan | `references/...` | hal. ... |
| Sitasi & daftar pustaka | `references/...` | hal. ... |
| Formulir & lampiran | `references/...` | hal. ... |
| Ceklist revisi | `references/...` | — |

## Aturan kunci yang sering ditanyakan

- **Sistematika:** ...
- **Format:** kertas ..., margin ..., font ..., spasi ..., nomor halaman ...
- **Abstrak:** ...
- **Sitasi:** ...
- **Administrasi & ujian:** ...

## Ambiguitas yang diketahui

- ...

## Generator `.docx`

```bash
uv run --with python-docx ../../scripts/buat_naskah_docx.py \
  --profil {{SLUG}} --pendekatan kuantitatif \
  --judul "JUDUL" --nama "Nama" --nim "NIM" --tahun 2026 --output naskah.docx
```
```

## 2. profil.json

```json
{
  "id": "{{SLUG}}",
  "label": "{{Nama kampus — prodi (tahun pedoman)}}",
  "alias": [],
  "institusi": "{{Nama Perguruan Tinggi}}",
  "prodi": "{{Nama Program Studi}}",
  "jurusan": "{{Nama Jurusan/Fakultas (opsional)}}",
  "kota": "{{Kota}}",
  "gelar": "{{Sarjana (S1)}}",
  "istilah_karya": "{{Skripsi}}",
  "materai": "{{Rp10.000}}",
  "format": {
    "font": "{{Times New Roman}}",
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

Field opsional yang didukung script: `salam_pembuka_prakata`, `salam_penutup_prakata`, `catatan_halaman_pengesahan`, `logo_placeholder_sampul`, `logo_placeholder_judul`, `kalimat_pengajuan`, `baris_blok`, `abstrak_maks_kata`, `kata_kunci_maks`, `catatan_sumber_teori`, `catatan_penelitian_terdahulu` (`{"kuantitatif": "...", "kualitatif": "...", "produk": "..."}`), `catatan_hipotesis`, `langkah_manual`.

## 3. Checklist validasi

- [ ] Semua aturan berasal dari pedoman resmi dan menyebut halaman/butir.
- [ ] Cakupan kampus/prodi/jenjang jelas; tidak mencampur aturan kampus lain.
- [ ] `profil.json` valid (JSON) dan lolos uji generator `.docx`.
- [ ] Ambiguitas pedoman dicatat, bukan ditebak.
