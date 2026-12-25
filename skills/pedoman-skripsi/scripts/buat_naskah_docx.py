#!/usr/bin/env python3
"""Generator kerangka naskah skripsi/Tugas Akhir (.docx) lintas kampus.

Membuat file .docx berisi kerangka naskah lengkap sesuai pendekatan
(kuantitatif / kualitatif / rancangan-desain produk):
  - Bagian awal: sampul, halaman judul, pernyataan keaslian, halaman
    persetujuan & pengesahan (placeholder), prakata, abstrak (ID),
    abstract (EN), daftar isi (field TOC), daftar tabel, daftar gambar,
    daftar lampiran.
  - Bagian utama: Bab I-V sesuai pendekatan lengkap dengan sub-bab +
    catatan pengisian.
  - Bagian akhir: Daftar Pustaka dan Lampiran.

Identitas kampus, istilah karya, dan format diambil dari profil kampus
(file JSON di folder profiles/) atau default umum bila tanpa profil.
Dengan `--profil pnb-administrasi-bisnis-2026`, script memakai format
Pedoman TA 2026 PNB (Arial 12, margin 4-4-3-3, spasi 2, dll.). Tanpa
profil, script memakai default umum dengan placeholder identitas yang
wajib disesuaikan pengguna.

Format yang diatur otomatis (mengikuti profil/default umum):
  - Ukuran kertas A4, margin, jenis & ukuran huruf, spasi teks/awal/abstrak,
    indentasi baris pertama, tab sub-bab.
  - Judul bab (Heading 1) rata tengah di halaman baru; sub-bab (Heading 2)
    bernomor angka Arab bertingkat; judul tanpa titik akhir.
  - Nomor halaman: bagian awal = angka Romawi kecil di bawah tengah;
    isi = angka Arab di kanan atas, kecuali halaman pertama tiap bab di
    bawah tengah (different first page).
  - Teks justify + indentasi; abstrak satu spasi.

Pemakaian (generik):
  uv run --with python-docx scripts/buat_naskah_docx.py \\
      --pendekatan kuantitatif --judul "JUDUL" \\
      --nama "Nama" --nim "12345" --tahun 2026 \\
      --kampus "Nama Kampus" --prodi "Nama Prodi" --kota "Kota" \\
      --gelar "Sarjana (S1)" --output naskah.docx

Pemakaian (profil PNB):
  uv run --with python-docx scripts/buat_naskah_docx.py \\
      --profil pnb-administrasi-bisnis-2026 \\
      --pendekatan kuantitatif --judul "JUDUL" \\
      --nama "Nama" --nim "2215713001" --tahun 2026 --output naskah.docx

Tanpa uv: pip install python-docx lalu python3 buat_naskah_docx.py ...
"""

from __future__ import annotations

import argparse
import copy
import datetime as _dt
import json
import re
import sys
from pathlib import Path

try:
    from docx import Document
    from docx.enum.section import WD_SECTION
    from docx.enum.style import WD_STYLE_TYPE
    from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.shared import Cm, Pt, RGBColor
except ImportError as exc:  # pragma: no cover
    sys.stderr.write(
        "python-docx belum terpasang.\n"
        "Jalankan: uv run --with python-docx scripts/buat_naskah_docx.py ...\n"
        "atau: python3 -m pip install python-docx\n"
    )
    raise SystemExit(1) from exc

SCRIPT_DIR = Path(__file__).resolve().parent
PROFILES_DIR = SCRIPT_DIR.parent / "profiles"

DEFAULT_PROFILE = {
    "id": "generik",
    "label": "Default umum (tanpa profil kampus)",
    "institusi": "[NAMA PERGURUAN TINGGI]",
    "prodi": "[PROGRAM STUDI]",
    "jurusan": "",
    "kota": "[KOTA]",
    "gelar": "[GELAR]",
    "istilah_karya": "Skripsi/Tugas Akhir",
    "materai": "sesuai ketentuan kampus",
    "salam_pembuka_prakata": "",
    "salam_penutup_prakata": "",
    "catatan_halaman_pengesahan": (
        "[Halaman ini disiapkan mengikuti format lembar persetujuan dan pengesahan kampus. "
        "Gunakan formulir/format resmi dari program studi atau sistem informasi akademik "
        "kampus; unduh dan sisipkan menggantikan halaman ini.]"
    ),
    "logo_placeholder_sampul": "[Sisipkan logo kampus di sini - hitam putih]",
    "logo_placeholder_judul": "[Sisipkan logo kampus di sini - berwarna]",
    "abstrak_maks_kata": 200,
    "kata_kunci_maks": 5,
    "catatan_sumber_teori": (
        "Gunakan buku dan jurnal ilmiah yang mutakhir (cek pedoman kampus untuk batas tahun terbit)."
    ),
    "catatan_penelitian_terdahulu": {
        "kuantitatif": (
            "Sertakan penelitian terdahulu dari jurnal bereputasi dalam 5 tahun terakhir "
            "sesuai jumlah minimum yang ditetapkan pedoman kampus; sajikan sistematis dan "
            "bandingkan dengan penelitian ini dalam bentuk tabel mapping."
        ),
        "kualitatif": (
            "Sertakan penelitian terdahulu dari jurnal bereputasi dalam 5 tahun terakhir "
            "sesuai jumlah minimum yang ditetapkan pedoman kampus; sajikan secara naratif "
            "dan sistematis untuk memperkuat teori."
        ),
        "produk": (
            "Sertakan penelitian terdahulu dari jurnal bereputasi dalam 5 tahun terakhir "
            "sesuai jumlah minimum yang ditetapkan pedoman kampus; sajikan secara naratif "
            "dan sistematis untuk memperkuat teori."
        ),
    },
    "catatan_hipotesis": (
        "Tulis hipotesis penelitian sebagai jawaban sementara yang disimpulkan dari tinjauan "
        "pustaka dan tujuan penelitian. Sertakan penelitian terdahulu yang mendukung hipotesis "
        "sesuai ketentuan pedoman kampus."
    ),
    "format": {
        "font": "Arial",
        "ukuran_font": 12,
        "ukuran_judul": 18,
        "ukuran_identitas": 14,
        "ukuran_blok_institusi": 16,
        "margin_atas_cm": 4,
        "margin_kiri_cm": 4,
        "margin_bawah_cm": 3,
        "margin_kanan_cm": 3,
        "spasi_teks": 2.0,
        "spasi_awal": 1.15,
        "spasi_abstrak": 1.0,
        "indentasi_cm": 1.27,
        "tab_subbab_cm": 1.27,
    },
    "langkah_manual": [
        "Buka file, aktifkan editing view, lalu ganti placeholder [ ... ] dengan isi naskah.",
        "Sisipkan logo kampus menggantikan teks placeholder logo.",
        "Klik kanan Daftar Isi -> Update Field (F9) untuk memperbarui daftar isi.",
        "Ganti halaman Persetujuan & Pengesahan dengan format resmi kampus; tempel materai bila diwajibkan.",
        "Lengkapi Daftar Tabel/Gambar/Lampiran, Daftar Pustaka, dan periksa tata letak sesuai pedoman kampus.",
    ],
}


def _deep_merge(base: dict, override: dict) -> dict:
    result = copy.deepcopy(base)
    for key, value in override.items():
        if isinstance(value, dict) and isinstance(result.get(key), dict):
            result[key] = _deep_merge(result[key], value)
        else:
            result[key] = copy.deepcopy(value)
    return result


def _iter_builtin_profiles() -> list[tuple[Path, dict]]:
    found: list[tuple[Path, dict]] = []
    if PROFILES_DIR.is_dir():
        for path in sorted(PROFILES_DIR.glob("*/profil.json")):
            try:
                data = json.loads(path.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError) as exc:
                sys.stderr.write(f"Profil tidak valid {path}: {exc}\n")
                continue
            found.append((path.parent, data))
    return found


def available_profiles() -> list[str]:
    names: list[str] = []
    for folder, data in _iter_builtin_profiles():
        pid = data.get("id", folder.name)
        aliases = data.get("alias", [])
        suffix = f" (alias: {', '.join(aliases)})" if aliases else ""
        names.append(f"{pid}{suffix}")
    return names


def load_profile(value: str | None) -> dict:
    """Muat profil dari id bawaan, alias, folder, atau path file JSON."""
    if not value:
        return _deep_merge(DEFAULT_PROFILE, {})

    candidate = Path(value).expanduser()
    data: dict | None = None
    if candidate.exists():
        file_path = candidate / "profil.json" if candidate.is_dir() else candidate
        if not file_path.is_file():
            raise SystemExit(f"Profil tidak ditemukan: {file_path}")
        try:
            data = json.loads(file_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            raise SystemExit(f"Gagal membaca profil {file_path}: {exc}") from exc
    elif value.endswith(".json") or "/" in value or "\\" in value:
        raise SystemExit(f"File profil tidak ditemukan: {value}")

    if data is None:
        for folder, profile_data in _iter_builtin_profiles():
            keys = {folder.name, str(profile_data.get("id", ""))}
            keys.update(str(item) for item in profile_data.get("alias", []))
            if value in keys:
                data = profile_data
                break

    if data is None:
        daftar = "; ".join(available_profiles()) or "(belum ada profil bawaan)"
        raise SystemExit(
            f"Profil '{value}' tidak dikenal.\nProfil bawaan: {daftar}\n"
            "Gunakan id/alias profil, path file profil.json, atau jalankan tanpa --profil "
            "untuk default umum."
        )

    return _deep_merge(DEFAULT_PROFILE, data)


PROFIL: dict = copy.deepcopy(DEFAULT_PROFILE)
FMT: dict = PROFIL["format"]
FONT = FMT["font"]
BASE_SIZE = int(FMT["ukuran_font"])


def apply_profile(profile: dict) -> None:
    global PROFIL, FMT, FONT, BASE_SIZE
    PROFIL = profile
    FMT = PROFIL["format"]
    FONT = str(FMT["font"])
    BASE_SIZE = int(FMT["ukuran_font"])

# ---------------------------------------------------------------------------
# Data sistematika tiga pendekatan (Pedoman TA 2026, hal. 18-19; isi: hal. 21-28)
# ---------------------------------------------------------------------------

PLACEHOLDER_1_1 = (
    "[Tulis latar belakang masalah: bandingkan kondisi ideal menurut teori dengan kondisi "
    "nyata di lapangan; uraikan isu/fenomena, teori yang mendasari, research gap, data/fakta "
    "pendukung, variabel yang diteliti, serta objek dan lokasi penelitian.]"
)
PLACEHOLDER_1_2 = (
    "[Tulis rumusan masalah dalam bentuk pertanyaan yang jelas, spesifik, dan dapat diteliti, "
    "diturunkan dari latar belakang masalah.]"
)
PLACEHOLDER_1_3 = (
    "[Tulis tujuan penelitian yang diturunkan dari rumusan masalah; gunakan kata kerja terukur "
    "seperti mengidentifikasi, menganalisis, mengevaluasi, atau merumuskan.]"
)
PLACEHOLDER_1_4 = (
    "[Tulis manfaat penelitian: manfaat teoritis (pengembangan ilmu/penerapan teori dalam "
    "konteks tertentu) dan manfaat praktis (bagi perusahaan, instansi, masyarakat, peneliti lain).]"
)


def _teori_placeholder(pendekatan: str) -> str:
    catatan = PROFIL.get("catatan_penelitian_terdahulu", {})
    terdahulu = catatan.get(pendekatan) or catatan.get("kualitatif", "")
    sumber = PROFIL.get(
        "catatan_sumber_teori",
        "Gunakan buku dan jurnal ilmiah yang mutakhir (cek pedoman kampus untuk batas tahun terbit).",
    )
    return (
        "[Tulis landasan teori yang relevan dengan judul, rumusan masalah, dan tujuan penelitian. "
        + sumber + " " + terdahulu + "]"
    )


def _hipotesis_placeholder() -> str:
    catatan = PROFIL.get(
        "catatan_hipotesis",
        "Tulis hipotesis penelitian sebagai jawaban sementara yang disimpulkan dari tinjauan "
        "pustaka dan tujuan penelitian. Sertakan penelitian terdahulu yang mendukung sesuai "
        "ketentuan pedoman kampus.",
    )
    return "[" + catatan + "]"


PLACEHOLDER_2_2 = (
    "[Tulis kerangka pemikiran penelitian: alur logis berdasarkan teori dan penelitian terdahulu "
    "untuk memahami masalah dan mencapai tujuan; sajikan naratif hubungan antarvariabel/unsur "
    "penelitian dan/atau bagan/diagram.]"
)
PLACEHOLDER_3_1 = (
    "[Jelaskan lokasi penelitian dan alasan pemilihannya sesuai pendekatan: kuantitatif = lokasi "
    "menyediakan data numerik relevan; kualitatif = akses terhadap informan/fenomena; rancangan/"
    "desain produk = tempat yang mendukung proses desain dan pengujian produk.]"
)
PLACEHOLDER_3_2 = (
    "[Jelaskan objek penelitian sesuai pendekatan: kuantitatif = variabel yang dapat diukur "
    "secara statistik; kualitatif = fenomena/pengalaman yang dikaji mendalam; rancangan/desain "
    "produk = produk, sistem, atau layanan yang dikembangkan dan diuji untuk kebutuhan pengguna.]"
)
PLACEHOLDER_JENIS_DATA = (
    "[Uraikan jenis data (kuantitatif/kualitatif) dan sumber data (primer/sekunder) sesuai "
    "pendekatan penelitian: kuantitatif = kuesioner & laporan statistik; kualitatif = wawancara "
    "mendalam/observasi & dokumen/referensi tertulis; rancangan/desain produk = hasil uji coba "
    "prototipe & umpan balik pengguna serta studi literatur/referensi desain.]"
)
PLACEHOLDER_PENGUMPULAN = (
    "[Jelaskan metode pengumpulan data yang digunakan beserta instrumennya: kuantitatif = "
    "kuesioner/survei/eksperimen terstruktur; kualitatif = wawancara mendalam/observasi/studi "
    "kasus; rancangan/desain produk = pengujian prototipe, observasi penggunaan produk, "
    "wawancara, atau diskusi kelompok.]"
)


def _analisis_placeholder(pendekatan: str) -> str:
    if pendekatan == "kuantitatif":
        return (
            "[Jelaskan metode analisis data: statistik deskriptif (mean, median, modus, persentase, "
            "standar deviasi); pengujian instrumen (uji validitas, uji reliabilitas); uji asumsi "
            "klasik (normalitas, multikolinearitas, heteroskedastisitas) bila analisis utama regresi "
            "linear; uji hipotesis (regresi linear, uji t, uji F, koefisien determinasi R²) sesuai "
            "rumusan masalah dan hipotesis.]"
        )
    if pendekatan == "kualitatif":
        return (
            "[Jelaskan metode analisis data kualitatif: reduksi data; penyajian data (naratif, "
            "tabel, diagram); penarikan kesimpulan dan verifikasi; sebutkan pendekatan analisis "
            "(mis. analisis tematik atau naratif).]"
        )
    return (
        "[Jelaskan analisis data rancangan/desain produk secara deskriptif analitis: analisis "
        "kebutuhan pengguna/permasalahan yang melatarbelakangi desain; pengolahan data hasil uji "
        "coba produk/prototipe; identifikasi masukan, umpan balik, atau kendala pengguna/"
        "stakeholder; penyusunan rekomendasi penyempurnaan produk.]"
    )


PLACEHOLDER_4_1 = (
    "[Jelaskan lokasi penelitian/projek: nama dan alamat lokasi; jenis usaha atau bidang kerja; "
    "sejarah dan struktur organisasi secara umum (jika perlu); alasan pemilihan lokasi; kondisi "
    "yang relevan dengan topik (sistem pelayanan, proses bisnis, teknologi yang digunakan). Jika "
    "penelitian daring/berbasis data sekunder: asal data atau platform dan konteks penggunaannya.]"
)


def _hasil_placeholder(pendekatan: str) -> str:
    if pendekatan == "kuantitatif":
        return (
            "[Sajikan hasil penelitian tanpa interpretasi atau opini peneliti: tabel, grafik, atau "
            "diagram yang dilengkapi penjelasan angka seperti persentase, rata-rata, atau hasil uji "
            "statistik tertentu.]"
        )
    if pendekatan == "kualitatif":
        return (
            "[Sajikan hasil penelitian tanpa interpretasi atau opini peneliti: kutipan pernyataan "
            "informan, ringkasan tema/kategori yang ditemukan, serta pola atau fenomena yang muncul "
            "selama pengumpulan data.]"
        )
    return (
        "[Sajikan deskripsi produk yang dihasilkan tanpa interpretasi atau opini peneliti: "
        "visualisasi desain, spesifikasi produk, serta hasil uji coba atau validasi (jika dilakukan).]"
    )


PLACEHOLDER_4_3 = (
    "[Tulis pembahasan: makna dan implikasi hasil penelitian; kaitkan dengan teori-teori pada "
    "tinjauan pustaka; jawab rumusan masalah; bandingkan dengan penelitian terdahulu; jelaskan "
    "temuan unik/perbedaan; uraikan relevansi hasil terhadap praktik nyata di bidang/konteks "
    "penelitian. Harus logis, kritis, dan mendalam.]"
)
PLACEHOLDER_5_1 = (
    "[Tulis simpulan yang langsung menjawab rumusan masalah dan tujuan penelitian, disusun sesuai "
    "urutan rumusan masalah, singkat, jelas, berdasarkan data/temuan, tanpa opini.]"
)
PLACEHOLDER_5_2 = (
    "[Tulis saran yang praktis, relevan, dan sesuai hasil penelitian/produk, ditujukan kepada pihak "
    "terkait atau untuk penelitian selanjutnya.]"
)


def build_struktur(pendekatan: str) -> list[dict]:
    """Mengembalikan daftar bab -> sub-bab sesuai tabel sistematika pedoman."""
    bab1 = {
        "nomor": "I",
        "judul": "PENDAHULUAN",
        "subbab": [
            ("1.1", "Latar Belakang Masalah", PLACEHOLDER_1_1),
            ("1.2", "Rumusan Masalah", PLACEHOLDER_1_2),
            ("1.3", "Tujuan Penelitian", PLACEHOLDER_1_3),
            ("1.4", "Manfaat Penelitian", PLACEHOLDER_1_4),
        ],
    }
    bab5 = {
        "nomor": "V",
        "judul": "PENUTUP",
        "subbab": [
            ("5.1", "Simpulan", PLACEHOLDER_5_1),
            ("5.2", "Saran", PLACEHOLDER_5_2),
        ],
    }

    if pendekatan == "kuantitatif":
        bab2 = {
            "nomor": "II",
            "judul": "TINJAUAN PUSTAKA",
            "subbab": [
                ("2.1", "Landasan Teori", _teori_placeholder("kuantitatif")),
                ("2.2", "Kerangka Pemikiran Penelitian", PLACEHOLDER_2_2),
                ("2.3", "Hipotesis Penelitian", _hipotesis_placeholder()),
            ],
        }
        bab3 = {
            "nomor": "III",
            "judul": "METODE PENELITIAN",
            "subbab": [
                ("3.1", "Lokasi Penelitian", PLACEHOLDER_3_1),
                ("3.2", "Objek Penelitian", PLACEHOLDER_3_2),
                (
                    "3.3",
                    "Populasi dan Sampel Penelitian",
                    "[Jelaskan populasi (seluruh subjek/objek sasaran penelitian), sampel (sebagian "
                    "populasi yang diteliti), teknik pengambilan sampel (mis. random sampling, "
                    "purposive sampling, stratified sampling), alasan, jumlah sampel, kriteria "
                    "inklusi/eksklusi, dan keterwakilan sampel terhadap populasi.]",
                ),
                (
                    "3.4",
                    "Definisi Operasional Variabel Penelitian",
                    "[Sajikan tabel definisi operasional variabel dengan kolom: No | Variabel | "
                    "Definisi Teoritis | Indikator | Skala Pengukuran. Jelaskan definisi yang "
                    "spesifik dan terukur, indikator, serta skala pengukuran (nominal, ordinal, "
                    "interval, rasio).]",
                ),
                ("3.5", "Jenis dan Sumber Data", PLACEHOLDER_JENIS_DATA),
                ("3.6", "Metode Pengumpulan Data", PLACEHOLDER_PENGUMPULAN),
                ("3.7", "Metode Analisis Data", _analisis_placeholder("kuantitatif")),
            ],
        }
        bab4 = {
            "nomor": "IV",
            "judul": "HASIL DAN PEMBAHASAN PENELITIAN",
            "subbab": [
                ("4.1", "Gambaran Umum Penelitian", PLACEHOLDER_4_1),
                ("4.2", "Hasil Penelitian", _hasil_placeholder("kuantitatif")),
                ("4.3", "Pembahasan", PLACEHOLDER_4_3),
            ],
        }
    elif pendekatan == "kualitatif":
        bab2 = {
            "nomor": "II",
            "judul": "TINJAUAN PUSTAKA",
            "subbab": [
                ("2.1", "Landasan Teori", _teori_placeholder("kualitatif")),
                ("2.2", "Kerangka Pemikiran Penelitian", PLACEHOLDER_2_2),
            ],
        }
        bab3 = {
            "nomor": "III",
            "judul": "METODE PENELITIAN",
            "subbab": [
                ("3.1", "Lokasi Penelitian", PLACEHOLDER_3_1),
                ("3.2", "Objek Penelitian", PLACEHOLDER_3_2),
                (
                    "3.3",
                    "Teknik Penentuan Informan",
                    "[Jelaskan teknik penentuan informan (mis. purposive, snowball, atau teknik lain "
                    "yang sesuai), alasan memilih teknik tersebut, jumlah informan, dan kriteria "
                    "pemilihan informan (mis. pengalaman, posisi, keterlibatan langsung). Gunakan "
                    "istilah informan, bukan sampel; bila memakai sampel karena populasi besar, "
                    "jelaskan metode penentuan sampelnya seperti penelitian kuantitatif.]",
                ),
                ("3.4", "Jenis dan Sumber Data", PLACEHOLDER_JENIS_DATA),
                ("3.5", "Metode Pengumpulan Data", PLACEHOLDER_PENGUMPULAN),
                ("3.6", "Metode Analisis Data", _analisis_placeholder("kualitatif")),
            ],
        }
        bab4 = {
            "nomor": "IV",
            "judul": "HASIL DAN PEMBAHASAN PENELITIAN",
            "subbab": [
                ("4.1", "Gambaran Umum Lokasi Penelitian", PLACEHOLDER_4_1),
                ("4.2", "Hasil Penelitian", _hasil_placeholder("kualitatif")),
                ("4.3", "Pembahasan", PLACEHOLDER_4_3),
            ],
        }
    else:  # rancangan/desain produk
        bab2 = {
            "nomor": "II",
            "judul": "TINJAUAN PUSTAKA",
            "subbab": [
                ("2.1", "Landasan Teori", _teori_placeholder("produk")),
                ("2.2", "Kerangka Pemikiran Penelitian", PLACEHOLDER_2_2),
            ],
        }
        bab3 = {
            "nomor": "III",
            "judul": "METODE PENELITIAN",
            "subbab": [
                ("3.1", "Lokasi Penelitian", PLACEHOLDER_3_1),
                ("3.2", "Objek Penelitian", PLACEHOLDER_3_2),
                (
                    "3.3",
                    "Langkah-Langkah dan Bahan/Alat Rancangan atau Desain Produk",
                    "[Jelaskan secara sistematis langkah-langkah merancang/membuat produk: "
                    "identifikasi kebutuhan -> perencanaan -> desain awal -> uji coba -> "
                    "penyempurnaan produk. Sebutkan bahan atau alat yang digunakan: perangkat keras, "
                    "perangkat lunak, maupun bahan baku lain yang relevan.]",
                ),
                ("3.4", "Jenis dan Sumber Data", PLACEHOLDER_JENIS_DATA),
                ("3.5", "Metode Pengumpulan Data", PLACEHOLDER_PENGUMPULAN),
                ("3.6", "Metode Analisis Data", _analisis_placeholder("produk")),
            ],
        }
        bab4 = {
            "nomor": "IV",
            "judul": "HASIL DAN PEMBAHASAN PENELITIAN",
            "subbab": [
                ("4.1", "Gambaran Umum Lokasi Projek", PLACEHOLDER_4_1),
                ("4.2", "Hasil Rancangan/Produk", _hasil_placeholder("produk")),
                ("4.3", "Pembahasan", PLACEHOLDER_4_3),
            ],
        }

    return [bab1, bab2, bab3, bab4, bab5]


# ---------------------------------------------------------------------------
# Helper format dokumen
# ---------------------------------------------------------------------------

def force_rfonts(rpr, name: str | None = None) -> None:
    """Memaksa rFonts (ascii/hAnsi/eastAsia/cs) dan menghapus atribut theme."""
    name = name or FONT
    rfonts = rpr.get_or_add_rFonts()
    for attr in ("asciiTheme", "hAnsiTheme", "eastAsiaTheme", "cstheme"):
        key = qn("w:" + attr)
        if key in rfonts.attrib:
            del rfonts.attrib[key]
    for attr in ("ascii", "hAnsi", "eastAsia", "cs"):
        rfonts.set(qn("w:" + attr), name)


def style_font(style, *, size: int | None = None, bold: bool = False,
               italic: bool = False) -> None:
    style.font.name = FONT
    style.font.size = Pt(size if size is not None else BASE_SIZE)
    style.font.bold = bold
    style.font.italic = italic
    style.font.color.rgb = RGBColor(0, 0, 0)
    rpr = style.element.get_or_add_rPr()
    force_rfonts(rpr)
    color = rpr.find(qn("w:color"))
    if color is not None:
        for attr in ("themeColor", "themeShade", "themeTint"):
            color.attrib.pop(qn("w:" + attr), None)


def add_style(
    doc,
    name: str,
    *,
    size: int | None = None,
    bold: bool = False,
    italic: bool = False,
    align=None,
    line_spacing=None,
    first_line=None,
    left_indent=None,
    space_before: float = 0,
    space_after: float = 0,
    keep_with_next: bool = False,
    tab_at_cm: float | None = None,
):
    styles = doc.styles
    st = styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
    st.base_style = styles["Normal"]
    style_font(st, size=size, bold=bold, italic=italic)
    pf = st.paragraph_format
    if align is not None:
        pf.alignment = align
    if line_spacing is not None:
        pf.line_spacing = line_spacing
    if first_line is not None:
        pf.first_line_indent = first_line
    if left_indent is not None:
        pf.left_indent = left_indent
    pf.space_before = Pt(space_before)
    pf.space_after = Pt(space_after)
    pf.keep_with_next = keep_with_next
    if tab_at_cm is not None:
        pf.tab_stops.add_tab_stop(Cm(tab_at_cm))
    return st


def setup_normal_and_headings(doc) -> None:
    styles = doc.styles
    spasi_teks = float(FMT.get("spasi_teks", 2.0))
    spasi_awal = float(FMT.get("spasi_awal", 1.15))
    spasi_abstrak = float(FMT.get("spasi_abstrak", 1.0))
    indentasi = float(FMT.get("indentasi_cm", 1.27))
    tab_subbab = float(FMT.get("tab_subbab_cm", 1.27))

    normal = styles["Normal"]
    style_font(normal, bold=False, italic=False)
    pf = normal.paragraph_format
    pf.line_spacing = 1.0
    pf.space_before = Pt(0)
    pf.space_after = Pt(0)
    pf.alignment = WD_ALIGN_PARAGRAPH.LEFT

    # Heading 1 = judul bab: rata tengah, kapital, hitam, bold
    h1 = styles["Heading 1"]
    style_font(h1, bold=True, italic=False)
    pf = h1.paragraph_format
    pf.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pf.line_spacing = spasi_teks
    pf.first_line_indent = Cm(0)
    pf.left_indent = Cm(0)
    pf.space_before = Pt(0)
    pf.space_after = Pt(0)
    pf.keep_with_next = True

    # Heading 2 = sub-bab: kiri, bold, hitam, nomor + tab
    h2 = styles["Heading 2"]
    style_font(h2, bold=True, italic=False)
    pf = h2.paragraph_format
    pf.alignment = WD_ALIGN_PARAGRAPH.LEFT
    pf.line_spacing = spasi_teks
    pf.first_line_indent = Cm(0)
    pf.left_indent = Cm(0)
    pf.space_before = Pt(0)
    pf.space_after = Pt(0)
    pf.keep_with_next = True
    pf.tab_stops.add_tab_stop(Cm(tab_subbab))

    # Style khusus
    add_style(
        doc,
        "Isi Naskah",
        align=WD_ALIGN_PARAGRAPH.JUSTIFY,
        line_spacing=spasi_teks,
        first_line=Cm(indentasi),
    )
    add_style(
        doc,
        "Isi Awal",
        align=WD_ALIGN_PARAGRAPH.JUSTIFY,
        line_spacing=spasi_awal,
        first_line=Cm(0),
    )
    add_style(
        doc,
        "Isi Awal Kiri",
        align=WD_ALIGN_PARAGRAPH.LEFT,
        line_spacing=spasi_awal,
        first_line=Cm(0),
    )
    add_style(
        doc,
        "Judul Awal",
        align=WD_ALIGN_PARAGRAPH.CENTER,
        line_spacing=spasi_awal,
        first_line=Cm(0),
        bold=True,
        keep_with_next=True,
    )
    add_style(
        doc,
        "Abstrak",
        align=WD_ALIGN_PARAGRAPH.JUSTIFY,
        line_spacing=spasi_abstrak,
        first_line=Cm(0),
    )
    add_style(
        doc,
        "Tengah",
        align=WD_ALIGN_PARAGRAPH.CENTER,
        line_spacing=spasi_awal,
        first_line=Cm(0),
    )
    add_style(
        doc,
        "Kanan",
        align=WD_ALIGN_PARAGRAPH.RIGHT,
        line_spacing=spasi_awal,
        first_line=Cm(0),
    )


def set_run(run, *, size: int | None = None, bold: bool = False, italic: bool = False):
    run.font.name = FONT
    run.font.size = Pt(size if size is not None else BASE_SIZE)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = RGBColor(0, 0, 0)
    force_rfonts(run._element.get_or_add_rPr())
    return run


def add_text(doc, text: str, style: str, *, page_break_before: bool = False,
             size: int | None = None, bold: bool = False, italic: bool = False):
    p = doc.add_paragraph(style=style)
    if text:
        set_run(p.add_run(text), size=size, bold=bold, italic=italic)
    if page_break_before:
        p.paragraph_format.page_break_before = True
    return p


def add_centered_custom(doc, text: str, *, size: int | None = None, bold: bool = False,
                        spacing: float | None = None, align=WD_ALIGN_PARAGRAPH.CENTER,
                        space_before: float = 0, space_after: float = 0,
                        page_break_before: bool = False):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.alignment = align
    pf.line_spacing = spacing if spacing is not None else float(FMT.get("spasi_awal", 1.15))
    pf.first_line_indent = Cm(0)
    pf.space_before = Pt(space_before)
    pf.space_after = Pt(space_after)
    if page_break_before:
        pf.page_break_before = True
    if text:
        set_run(p.add_run(text), size=size, bold=bold)
    return p


def add_blank(doc, *, spacing: float = 1.0, space_before: float = 0):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.line_spacing = spacing
    pf.space_before = Pt(space_before)
    pf.space_after = Pt(0)
    return p


# ---------------------------------------------------------------------------
# Section, nomor halaman, header/footer
# ---------------------------------------------------------------------------

def setup_page(section) -> None:
    section.orientation = 0  # portrait
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(float(FMT.get("margin_atas_cm", 4)))
    section.left_margin = Cm(float(FMT.get("margin_kiri_cm", 4)))
    section.bottom_margin = Cm(float(FMT.get("margin_bawah_cm", 3)))
    section.right_margin = Cm(float(FMT.get("margin_kanan_cm", 3)))
    section.header_distance = Cm(1.5)
    section.footer_distance = Cm(1.5)
    section.gutter = Cm(0)


def clear_pgnum(section) -> None:
    sectPr = section._sectPr
    for el in sectPr.findall(qn("w:pgNumType")):
        sectPr.remove(el)


def set_pgnum(section, fmt: str, start: int | None = None) -> None:
    clear_pgnum(section)
    pg = OxmlElement("w:pgNumType")
    pg.set(qn("w:fmt"), fmt)
    if start is not None:
        pg.set(qn("w:start"), str(start))
    successors = (
        "w:cols", "w:formProt", "w:vAlign", "w:noEndnote", "w:titlePg",
        "w:textDirection", "w:bidi", "w:rtlGutter", "w:docGrid",
        "w:printerSettings", "w:sectPrChange",
    )
    sectPr = section._sectPr
    try:
        sectPr.insert_element_before(pg, *successors)
    except Exception:
        sectPr.append(pg)


def _clear_paragraph(p) -> None:
    for child in list(p._p):
        if child.tag != qn("w:pPr"):
            p._p.remove(child)


def add_page_field(paragraph) -> None:
    run = paragraph.add_run()
    set_run(run)
    r = run._r
    fld_begin = OxmlElement("w:fldChar")
    fld_begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = " PAGE "
    fld_sep = OxmlElement("w:fldChar")
    fld_sep.set(qn("w:fldCharType"), "separate")
    txt = OxmlElement("w:t")
    txt.text = "1"
    fld_end = OxmlElement("w:fldChar")
    fld_end.set(qn("w:fldCharType"), "end")
    for el in (fld_begin, instr, fld_sep, txt, fld_end):
        r.append(el)


def _container_paragraph(container):
    paras = container.paragraphs
    if paras:
        return paras[0]
    return container.add_paragraph()


def make_blank(container) -> None:
    p = _container_paragraph(container)
    _clear_paragraph(p)
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.0


def make_page_number(container, alignment) -> None:
    p = _container_paragraph(container)
    _clear_paragraph(p)
    p.style = container.part.document.styles["Normal"] if hasattr(container.part, "document") else p.style
    pf = p.paragraph_format
    pf.alignment = alignment
    pf.first_line_indent = Cm(0)
    pf.left_indent = Cm(0)
    pf.right_indent = Cm(0)
    pf.space_before = Pt(0)
    pf.space_after = Pt(0)
    pf.line_spacing = 1.0
    add_page_field(p)


def config_cover_section(section) -> None:
    setup_page(section)
    clear_pgnum(section)
    section.different_first_page_header_footer = False


def config_front_section(doc, section) -> None:
    """Bagian awal lainnya: angka Romawi kecil di bawah tengah, mulai i."""
    setup_page(section)
    set_pgnum(section, "lowerRoman", 1)
    section.different_first_page_header_footer = False
    hdr = section.header
    hdr.is_linked_to_previous = False
    make_blank(hdr)
    ftr = section.footer
    ftr.is_linked_to_previous = False
    make_blank(ftr)
    make_page_number(ftr, WD_ALIGN_PARAGRAPH.CENTER)


def config_chapter_section(doc, section, *, start_at: int | None = None) -> None:
    """Bagian isi: angka Arab kanan atas; halaman pertama bab di bawah tengah."""
    setup_page(section)
    clear_pgnum(section)
    if start_at is not None:
        set_pgnum(section, "decimal", start_at)
    section.different_first_page_header_footer = True

    # header default (halaman lanjutan): nomor di kanan atas
    hdr = section.header
    hdr.is_linked_to_previous = False
    make_blank(hdr)
    make_page_number(hdr, WD_ALIGN_PARAGRAPH.RIGHT)

    # footer default: kosong
    ftr = section.footer
    ftr.is_linked_to_previous = False
    make_blank(ftr)

    # halaman pertama bab: header kosong, footer nomor di tengah bawah
    fph = section.first_page_header
    fph.is_linked_to_previous = False
    make_blank(fph)
    fpf = section.first_page_footer
    fpf.is_linked_to_previous = False
    make_blank(fpf)
    make_page_number(fpf, WD_ALIGN_PARAGRAPH.CENTER)


def config_back_section(doc, section) -> None:
    """Daftar Pustaka & Lampiran: angka Arab lanjut di kanan atas."""
    setup_page(section)
    clear_pgnum(section)
    section.different_first_page_header_footer = False
    hdr = section.header
    hdr.is_linked_to_previous = False
    make_blank(hdr)
    make_page_number(hdr, WD_ALIGN_PARAGRAPH.RIGHT)
    ftr = section.footer
    ftr.is_linked_to_previous = False
    make_blank(ftr)


# ---------------------------------------------------------------------------
# TOC field
# ---------------------------------------------------------------------------

def add_toc_field(paragraph) -> None:
    run = paragraph.add_run()
    set_run(run)
    r = run._r
    fld_begin = OxmlElement("w:fldChar")
    fld_begin.set(qn("w:fldCharType"), "begin")
    fld_begin.set(qn("w:dirty"), "true")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = ' TOC \\o "1-3" \\h \\z \\u '
    fld_sep = OxmlElement("w:fldChar")
    fld_sep.set(qn("w:fldCharType"), "separate")
    txt = OxmlElement("w:t")
    txt.text = "Daftar isi belum diperbarui. Klik kanan di sini lalu pilih Update Field (F9)."
    fld_end = OxmlElement("w:fldChar")
    fld_end.set(qn("w:fldCharType"), "end")
    for el in (fld_begin, instr, fld_sep, txt, fld_end):
        r.append(el)


# ---------------------------------------------------------------------------
# Isi dokumen
# ---------------------------------------------------------------------------

def _block_institusi(tahun: str) -> list[str]:
    """Susun baris blok institusi dari profil atau dari field identitas."""
    baris = PROFIL.get("baris_blok")
    if baris:
        return [str(item).replace("{tahun}", str(tahun)) for item in baris]
    lines: list[str] = []
    prodi = str(PROFIL.get("prodi", "")).strip()
    jurusan = str(PROFIL.get("jurusan", "")).strip()
    institusi = str(PROFIL.get("institusi", "")).strip()
    kota = str(PROFIL.get("kota", "")).strip()
    if prodi:
        lines.append(f"PROGRAM STUDI {prodi.upper()}")
    if jurusan:
        lines.append(f"JURUSAN {jurusan.upper()}")
    if institusi:
        lines.append(institusi.upper())
    if kota:
        lines.append(kota.upper())
    lines.append(str(tahun))
    return lines


def _kalimat_pengajuan() -> list[str]:
    kalimat = PROFIL.get("kalimat_pengajuan")
    if kalimat:
        return [str(item) for item in kalimat]
    gelar = str(PROFIL.get("gelar", "[GELAR]"))
    prodi = str(PROFIL.get("prodi", "[PROGRAM STUDI]"))
    return [
        "Untuk Memenuhi Persyaratan Dalam Memperoleh",
        f"Gelar {gelar} Program Studi {prodi}",
    ]


def _spasi_awal() -> float:
    return float(FMT.get("spasi_awal", 1.15))


def add_cover(doc, *, judul: str, nama: str, nim: str, tahun: str) -> None:
    # Judul dibiarkan membungkus otomatis (rata tengah). Untuk "segitiga terbaik",
    # pengguna dapat menambahkan line break manual di Word.
    uk_judul = int(FMT.get("ukuran_judul", 18))
    uk_identitas = int(FMT.get("ukuran_identitas", 14))
    uk_blok = int(FMT.get("ukuran_blok_institusi", 16))
    spasi_awal = _spasi_awal()
    add_centered_custom(doc, judul, size=uk_judul, bold=True, spacing=spasi_awal)
    add_centered_custom(
        doc,
        str(PROFIL.get("logo_placeholder_sampul", DEFAULT_PROFILE["logo_placeholder_sampul"])),
        size=BASE_SIZE, bold=False, spacing=spasi_awal, space_before=42, space_after=42,
    )
    add_centered_custom(doc, "Oleh", size=uk_identitas, bold=False, spacing=spasi_awal)
    add_centered_custom(doc, nama, size=uk_identitas, bold=True, spacing=spasi_awal)
    add_centered_custom(doc, f"NIM {nim}", size=uk_identitas, bold=True, spacing=spasi_awal)
    for i, line in enumerate(_block_institusi(tahun)):
        add_centered_custom(
            doc, line, size=uk_blok, bold=True, spacing=spasi_awal,
            space_before=110 if i == 0 else 0,
        )


def add_halaman_judul(doc, *, judul: str, nama: str, nim: str, tahun: str) -> None:
    uk_judul = int(FMT.get("ukuran_judul", 18))
    uk_identitas = int(FMT.get("ukuran_identitas", 14))
    uk_blok = int(FMT.get("ukuran_blok_institusi", 16))
    spasi_awal = _spasi_awal()
    add_centered_custom(doc, judul, size=uk_judul, bold=True, spacing=spasi_awal)
    kalimat = _kalimat_pengajuan()
    for i, line in enumerate(kalimat):
        add_centered_custom(
            doc, line, size=BASE_SIZE, spacing=spasi_awal,
            space_before=24 if i == 0 else 0,
        )
    add_centered_custom(
        doc,
        str(PROFIL.get("logo_placeholder_judul", DEFAULT_PROFILE["logo_placeholder_judul"])),
        size=BASE_SIZE, spacing=spasi_awal, space_before=36, space_after=36,
    )
    add_centered_custom(doc, "Oleh", size=uk_identitas, spacing=spasi_awal)
    add_centered_custom(doc, nama, size=uk_identitas, bold=True, spacing=spasi_awal)
    add_centered_custom(doc, f"NIM {nim}", size=uk_identitas, bold=True, spacing=spasi_awal)
    for i, line in enumerate(_block_institusi(tahun)):
        add_centered_custom(
            doc, line, size=uk_blok, bold=True, spacing=spasi_awal,
            space_before=88 if i == 0 else 0,
        )


def add_pernyataan_keaslian(doc, *, judul: str, nama: str, nim: str, tahun: str) -> None:
    istilah = str(PROFIL.get("istilah_karya", "Skripsi/Tugas Akhir"))
    spasi_awal = _spasi_awal()
    add_text(
        doc,
        f"SURAT PERNYATAAN KEASLIAN KARYA {istilah.upper()} *)",
        "Judul Awal",
        page_break_before=True,
    )
    add_blank(doc, spacing=spasi_awal)
    add_text(doc, "Yang bertanda tangan di bawah ini:", "Isi Awal Kiri")
    identitas = [("Nama", nama), ("NIM", nim)]
    prodi = str(PROFIL.get("prodi", "")).strip()
    jurusan = str(PROFIL.get("jurusan", "")).strip()
    if prodi and jurusan:
        identitas.append(("Prodi/Jurusan", f"{prodi}/{jurusan}"))
    elif prodi:
        identitas.append(("Program Studi", prodi))
    elif jurusan:
        identitas.append(("Jurusan", jurusan))
    for label, val in identitas:
        add_text(doc, f"{label:<18}: {val}", "Isi Awal Kiri")
    add_blank(doc, spacing=spasi_awal)
    add_text(doc, f"Dengan ini menyatakan bahwa naskah {istilah} saya dengan judul:", "Isi Awal")
    add_text(doc, f"\u201c{judul}\u201d", "Isi Awal")
    add_text(
        doc,
        f"adalah memang benar asli karya saya. Dengan ini saya juga menyatakan bahwa dalam naskah "
        f"{istilah} ini tidak terdapat karya orang lain yang pernah diajukan untuk memperoleh "
        "gelar di suatu perguruan tinggi, dan atau sepanjang pengetahuan saya juga tidak terdapat "
        "karya atau pendapat yang pernah ditulis atau diterbitkan oleh orang lain, kecuali yang "
        f"secara tertulis diacu dalam naskah {istilah} ini dan disebutkan pada daftar pustaka.",
        "Isi Awal",
    )
    add_text(
        doc,
        "Bilamana di kemudian hari ditemukan ketidaksesuaian dengan pernyataan ini, maka saya "
        "bersedia dituntut dan menerima sanksi akademis dalam bentuk apapun.",
        "Isi Awal",
    )
    add_blank(doc, spacing=1.0)
    kota = str(PROFIL.get("kota", "[KOTA]"))
    add_text(doc, f"{kota}, .............................. {tahun}", "Kanan")
    add_text(doc, "Yang menyatakan,", "Kanan")
    add_blank(doc, spacing=1.0)
    materai = str(PROFIL.get("materai", DEFAULT_PROFILE["materai"]))
    add_text(doc, f"[tempel materai {materai}]", "Kanan")
    add_blank(doc, spacing=1.0)
    add_text(doc, nama, "Kanan")
    add_text(doc, nim, "Kanan")
    add_blank(doc, spacing=1.0)
    add_text(doc, "*) Catatan: Lembar ini diletakkan sebelum halaman pengesahan.", "Isi Awal Kiri", italic=True)


def add_persetujuan_pengesahan(doc) -> None:
    add_text(doc, "LEMBAR PERSETUJUAN DAN PENGESAHAN", "Judul Awal", page_break_before=True)
    add_blank(doc, spacing=_spasi_awal())
    add_text(
        doc,
        str(PROFIL.get(
            "catatan_halaman_pengesahan",
            DEFAULT_PROFILE["catatan_halaman_pengesahan"],
        )),
        "Isi Awal",
        italic=True,
    )


def add_prakata(doc, *, nama: str, tahun: str) -> None:
    istilah = str(PROFIL.get("istilah_karya", "Skripsi/Tugas Akhir"))
    spasi_awal = _spasi_awal()
    add_text(doc, "PRAKATA", "Judul Awal", page_break_before=True)
    add_blank(doc, spacing=spasi_awal)
    pembuka = str(PROFIL.get("salam_pembuka_prakata", "")).strip()
    if pembuka:
        add_text(doc, pembuka, "Isi Awal Kiri")
    add_text(
        doc,
        "[Tulis prakata secara ringkas (1-2 halaman): latar belakang, tujuan penulisan, dan "
        f"ucapan terima kasih kepada pihak-pihak yang telah membantu penyusunan {istilah}.]",
        "Isi Naskah",
    )
    penutup = str(PROFIL.get("salam_penutup_prakata", "")).strip()
    if penutup:
        add_text(doc, penutup, "Isi Awal Kiri")
    add_blank(doc, spacing=1.0)
    kota = str(PROFIL.get("kota", "[KOTA]"))
    add_text(doc, f"{kota}, .............................. {tahun}", "Kanan")
    add_text(doc, "Penulis,", "Kanan")
    add_blank(doc, spacing=1.0)
    add_text(doc, nama, "Kanan")


def add_abstrak(doc) -> None:
    maks_kata = PROFIL.get("abstrak_maks_kata")
    batas_id = f"maksimal {maks_kata} kata" if maks_kata else "sesuai batas kata pedoman kampus"
    kata_kunci_maks = PROFIL.get("kata_kunci_maks")
    kk_id = f"maksimal {kata_kunci_maks} kata" if kata_kunci_maks else "sesuai pedoman kampus"
    batas_en = f"maximum {maks_kata} words" if maks_kata else "according to campus guideline"
    kk_en = f"maximum {kata_kunci_maks} words" if kata_kunci_maks else "according to campus guideline"
    spasi_awal = _spasi_awal()

    add_text(doc, "ABSTRAK", "Judul Awal", page_break_before=True)
    add_blank(doc, spacing=spasi_awal)
    add_text(
        doc,
        "[Tulis abstrak dalam bahasa Indonesia: memuat judul, perumusan masalah, tujuan "
        "penelitian, metode penelitian, dan hasil penelitian. Ketentuan: satu halaman, "
        f"{batas_id}, satu spasi, tanpa paragraf (satu blok teks), tanpa mencantumkan rumus/"
        "persamaan statistik. Hapus teks petunjuk ini setelah selesai.]",
        "Abstrak",
    )
    add_blank(doc, spacing=1.0)
    add_text(doc, f"Kata kunci: [kata kunci 1], [kata kunci 2], [{kk_id}]", "Abstrak")

    add_text(doc, "ABSTRACT", "Judul Awal", page_break_before=True)
    add_blank(doc, spacing=spasi_awal)
    add_text(
        doc,
        "[Write the English abstract here: state the title, research problem, research objective, "
        "method, and results. Requirements: one page, "
        f"{batas_en}, single spacing, no paragraph breaks, no statistical formulas/equations. "
        "Delete this instruction text when finished.]",
        "Abstrak",
    )
    add_blank(doc, spacing=1.0)
    add_text(doc, f"Keywords: [keyword 1], [keyword 2], [{kk_en}]", "Abstrak")


def add_daftar_awal(doc) -> None:
    spasi_awal = _spasi_awal()
    # Daftar Isi (field TOC)
    add_text(doc, "DAFTAR ISI", "Judul Awal", page_break_before=True)
    add_blank(doc, spacing=1.0)
    p = doc.add_paragraph(style="Isi Awal Kiri")
    add_toc_field(p)
    add_blank(doc, spacing=1.0)
    add_text(
        doc,
        "[Petunjuk: klik kanan pada daftar isi di atas lalu pilih Update Field (F9) agar nomor "
        "halaman terisi otomatis. Hapus teks petunjuk ini setelah selesai.]",
        "Isi Awal Kiri",
        italic=True,
    )

    add_text(doc, "DAFTAR TABEL", "Judul Awal", page_break_before=True)
    add_blank(doc, spacing=spasi_awal)
    add_text(
        doc,
        "[Belum ada tabel. Susun daftar tabel secara runut beserta nomor halaman; penomoran "
        "tabel mengikuti ketentuan kampus (default umum: mengikuti letak bab, mis. Tabel 3.1 = "
        "tabel pertama di Bab III). Hapus catatan ini setelah daftar diisi.]",
        "Isi Awal",
    )

    add_text(doc, "DAFTAR GAMBAR", "Judul Awal", page_break_before=True)
    add_blank(doc, spacing=spasi_awal)
    add_text(
        doc,
        "[Belum ada gambar. Susun daftar gambar secara runut beserta nomor halaman; penomoran "
        "gambar mengikuti ketentuan kampus (default umum: mengikuti letak bab, mis. Gambar 4.1 = "
        "gambar pertama di Bab IV). Hapus catatan ini setelah daftar diisi.]",
        "Isi Awal",
    )

    add_text(doc, "DAFTAR LAMPIRAN", "Judul Awal", page_break_before=True)
    add_blank(doc, spacing=spasi_awal)
    add_text(
        doc,
        "[Belum ada lampiran. Susun daftar lampiran secara runut beserta nomor halaman. Hapus "
        "catatan ini setelah daftar diisi.]",
        "Isi Awal",
    )


def add_bab(doc, bab: dict, *, first_bab: bool) -> None:
    # Heading 1: BAB <romawi> + baris baru + judul bab
    p = doc.add_paragraph(style="Heading 1")
    r1 = p.add_run(f"BAB {bab['nomor']}")
    set_run(r1, bold=True)
    r1.add_break(WD_BREAK.LINE)
    r2 = p.add_run(bab["judul"])
    set_run(r2, bold=True)
    for num, title, placeholder in bab["subbab"]:
        doc.add_paragraph(style="Heading 2").add_run(f"{num}\t{title}")
        doc.add_paragraph(placeholder, style="Isi Naskah")


def add_back_matter(doc) -> None:
    # Daftar Pustaka
    p = doc.add_paragraph(style="Heading 1")
    set_run(p.add_run("DAFTAR PUSTAKA"), bold=True)
    doc.add_paragraph(
        "[Susun Daftar Pustaka sesuai gaya sitasi yang ditetapkan pedoman kampus (default umum: "
        "APA edisi ke-7). Gunakan aplikasi manajemen referensi (mis. Mendeley, Zotero, EndNote) "
        "bila diwajibkan/dianjurkan. Cantumkan hanya sumber yang benar-benar dirujuk dalam naskah. "
        "Ikuti pola contoh pedoman kampus untuk setiap jenis sumber (buku, jurnal, e-book, "
        "prosiding, regulasi, skripsi, website, dll.). Hapus teks petunjuk ini setelah selesai.]",
        style="Isi Awal",
    )
    # Lampiran
    p2 = doc.add_paragraph(style="Heading 1")
    p2.paragraph_format.page_break_before = True
    set_run(p2.add_run("LAMPIRAN"), bold=True)
    doc.add_paragraph(
        "[Lampirkan data pendukung: kuesioner, pedoman wawancara, dokumentasi, hasil olahan data, "
        "desain produk, foto kegiatan, catatan/lembar bimbingan, surat izin pengambilan data (bila "
        "digunakan), dan dokumen lain yang relevan. Hapus teks petunjuk ini setelah selesai.]",
        style="Isi Awal",
    )


def set_core_properties(doc, *, judul: str, nama: str, pendekatan: str) -> None:
    cp = doc.core_properties
    cp.title = f"Kerangka {PROFIL.get('istilah_karya', 'Skripsi/Tugas Akhir')} - {judul}"
    cp.author = nama if not nama.startswith("[") else ""
    cp.subject = f"{PROFIL.get('label', 'Default umum')} - pendekatan {pendekatan}"
    cp.comments = (
        "Dibuat dengan scripts/buat_naskah_docx.py (skill pedoman-skripsi; "
        f"profil: {PROFIL.get('id', 'generik')})."
    )


def build_document(*, pendekatan: str, judul: str, nama: str, nim: str, tahun: str,
                   profile: dict | None = None):
    apply_profile(profile if profile is not None else copy.deepcopy(DEFAULT_PROFILE))
    doc = Document()
    setup_normal_and_headings(doc)

    # ---------- Bagian awal ----------
    # Section 1: Sampul (cover luar) tanpa nomor halaman
    s_cover = doc.sections[0]
    config_cover_section(s_cover)
    add_cover(doc, judul=judul, nama=nama, nim=nim, tahun=tahun)

    # Section 2: Bagian awal lainnya (romawi kecil bawah tengah)
    s_front = doc.add_section(WD_SECTION.NEW_PAGE)
    config_front_section(doc, s_front)
    add_halaman_judul(doc, judul=judul, nama=nama, nim=nim, tahun=tahun)
    add_pernyataan_keaslian(doc, judul=judul, nama=nama, nim=nim, tahun=tahun)
    add_persetujuan_pengesahan(doc)
    add_prakata(doc, nama=nama, tahun=tahun)
    add_abstrak(doc)
    add_daftar_awal(doc)

    # ---------- Bagian utama: Bab I - V ----------
    struktur = build_struktur(pendekatan)
    for i, bab in enumerate(struktur):
        s_bab = doc.add_section(WD_SECTION.NEW_PAGE)
        config_chapter_section(doc, s_bab, start_at=1 if i == 0 else None)
        add_bab(doc, bab, first_bab=(i == 0))

    # ---------- Bagian akhir: Daftar Pustaka + Lampiran ----------
    s_back = doc.add_section(WD_SECTION.NEW_PAGE)
    config_back_section(doc, s_back)
    add_back_matter(doc)

    set_core_properties(doc, judul=judul, nama=nama, pendekatan=pendekatan)
    return doc


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

PENDEKATAN_MAP = {
    "kuantitatif": "kuantitatif",
    "quantitative": "kuantitatif",
    "kualitatif": "kualitatif",
    "qualitative": "kualitatif",
    "produk": "produk",
    "rancangan-produk": "produk",
    "rancangan/desain produk": "produk",
    "desain-produk": "produk",
    "rancangan-desain-produk": "produk",
    "rancangan desain produk": "produk",
}


def normalize_pendekatan(value: str) -> str:
    key = value.strip().lower()
    if key not in PENDEKATAN_MAP:
        raise argparse.ArgumentTypeError(
            "Pendekatan tidak dikenal. Pilih: kuantitatif | kualitatif | produk "
            "(alias: rancangan-produk)."
        )
    return PENDEKATAN_MAP[key]


def _fmt_num(value) -> str:
    return f"{float(value):g}".replace(".", ",")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Buat kerangka naskah skripsi/Tugas Akhir (.docx) lintas kampus. "
            "Gunakan --profil untuk memakai aturan kampus bawaan, atau isi identitas "
            "kampus lewat flag (tanpa profil = default umum dengan placeholder)."
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "Contoh (generik, identitas lewat flag):\n"
            "  uv run --with python-docx scripts/buat_naskah_docx.py \\\n"
            "      --pendekatan kuantitatif --judul \"JUDUL\" \\\n"
            "      --nama \"Nama\" --nim \"12345\" --tahun 2026 \\\n"
            "      --kampus \"Nama Kampus\" --prodi \"Nama Prodi\" --kota \"Kota\" \\\n"
            "      --gelar \"Sarjana (S1)\" --output naskah.docx\n\n"
            "Contoh (profil PNB 2026):\n"
            "  uv run --with python-docx scripts/buat_naskah_docx.py \\\n"
            "      --profil pnb-administrasi-bisnis-2026 --pendekatan kuantitatif \\\n"
            "      --judul \"JUDUL\" --nama \"Nama\" --nim \"2215713001\" \\\n"
            "      --tahun 2026 --output naskah.docx\n"
        ),
    )
    parser.add_argument("--pendekatan", required=True, type=normalize_pendekatan,
                        help="kuantitatif | kualitatif | produk (rancangan/desain produk)")
    parser.add_argument("--profil", default=None,
                        help="id/alias profil bawaan, folder profil, atau path file profil.json")
    parser.add_argument("--judul", default=None,
                        help="Judul naskah (default: placeholder sesuai istilah karya profil)")
    parser.add_argument("--nama", default="[Nama Mahasiswa]", help="Nama mahasiswa")
    parser.add_argument("--nim", default="[NIM]", help="NIM/NPM mahasiswa")
    parser.add_argument("--tahun", default=str(_dt.date.today().year),
                        help="Tahun pada sampul/halaman judul (default: tahun ini)")
    parser.add_argument("--output", default="Naskah_Tugas_Akhir.docx",
                        help="Nama file .docx keluaran (default: Naskah_Tugas_Akhir.docx)")
    parser.add_argument("--kampus", default=None,
                        help="Nama perguruan tinggi (menimpa nilai dari profil)")
    parser.add_argument("--prodi", default=None,
                        help="Nama program studi (menimpa nilai dari profil)")
    parser.add_argument("--jurusan", default=None,
                        help="Nama jurusan/fakultas; string kosong untuk menyembunyikan baris jurusan")
    parser.add_argument("--kota", default=None,
                        help="Kota pada sampul/tanda tangan (menimpa nilai dari profil)")
    parser.add_argument("--gelar", default=None,
                        help="Gelar pada kalimat pengajuan, mis. 'Sarjana (S1)' (menimpa profil)")
    args = parser.parse_args(argv)

    profile = load_profile(args.profil)
    overrides = {
        "institusi": args.kampus,
        "prodi": args.prodi,
        "jurusan": args.jurusan,
        "kota": args.kota,
        "gelar": args.gelar,
    }
    for key, val in overrides.items():
        if val is not None:
            profile[key] = val
    if any(v is not None for v in (args.kampus, args.prodi, args.jurusan, args.kota)):
        profile.pop("baris_blok", None)
    if args.prodi is not None or args.gelar is not None:
        profile.pop("kalimat_pengajuan", None)
    apply_profile(profile)

    istilah = str(profile.get("istilah_karya", "Skripsi/Tugas Akhir"))
    default_judul = f"[JUDUL {istilah.upper()}]"
    judul = re.sub(r"\s+", " ", args.judul or default_judul).strip() or default_judul
    if args.judul and not judul.startswith("["):
        judul = judul.upper()
    output = args.output
    if not output.lower().endswith(".docx"):
        output += ".docx"

    doc = build_document(
        pendekatan=args.pendekatan,
        judul=judul,
        nama=args.nama,
        nim=args.nim,
        tahun=str(args.tahun),
        profile=profile,
    )
    doc.save(output)

    fmt = PROFIL["format"]
    print("Berhasil membuat kerangka naskah:")
    print(f"  File        : {output}")
    print(f"  Profil      : {PROFIL.get('label', 'Default umum')} [{PROFIL.get('id', 'generik')}]")
    print(f"  Pendekatan  : {args.pendekatan}")
    print(f"  Judul       : {judul}")
    print(f"  Nama / NIM  : {args.nama} / {args.nim}")
    print(f"  Tahun       : {args.tahun}")
    if PROFIL.get("id") == "generik":
        print("  Catatan     : tanpa --profil; identitas dan format memakai default umum. "
              "Verifikasi dengan pedoman kampus.")
    print()
    print("Yang sudah diatur otomatis (mengikuti profil/default umum):")
    print(
        f"  - A4; margin atas {_fmt_num(fmt['margin_atas_cm'])} cm, kiri "
        f"{_fmt_num(fmt['margin_kiri_cm'])} cm, bawah {_fmt_num(fmt['margin_bawah_cm'])} cm, "
        f"kanan {_fmt_num(fmt['margin_kanan_cm'])} cm; {fmt['font']} "
        f"{_fmt_num(fmt['ukuran_font'])} pt."
    )
    print(
        f"  - Spasi teks {_fmt_num(fmt['spasi_teks'])}, justify, indentasi baris pertama "
        f"{_fmt_num(fmt['indentasi_cm'])} cm; abstrak spasi {_fmt_num(fmt['spasi_abstrak'])}."
    )
    print("  - Judul bab (Heading 1) & sub-bab bernomor (Heading 2) sesuai sistematika.")
    print("  - Nomor halaman: romawi kecil bawah tengah (bagian awal); angka Arab kanan atas")
    print("    untuk isi, kecuali halaman pertama tiap bab di bawah tengah.")
    print(
        f"  - Sampul & halaman judul: judul {_fmt_num(fmt['ukuran_judul'])} pt, "
        f"Oleh/Nama/NIM {_fmt_num(fmt['ukuran_identitas'])} pt, blok institusi "
        f"{_fmt_num(fmt['ukuran_blok_institusi'])} pt."
    )
    print()
    print("Yang perlu Anda lakukan di Microsoft Word:")
    langkah = PROFIL.get("langkah_manual") or DEFAULT_PROFILE["langkah_manual"]
    for i, item in enumerate(langkah, 1):
        print(f"  {i}. {item}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
