#!/usr/bin/env python3
"""Generator kerangka naskah Tugas Akhir (TA) sesuai Pedoman TA 2026
Program Studi D3 Administrasi Bisnis, Jurusan Administrasi Bisnis,
Politeknik Negeri Bali.

Membuat file .docx berisi kerangka naskah lengkap:
  - Bagian awal: sampul, halaman judul, pernyataan keaslian, halaman
    persetujuan & pengesahan (placeholder SINTARA), prakata, abstrak (ID),
    abstract (EN), daftar isi (field TOC), daftar tabel, daftar gambar,
    daftar lampiran.
  - Bagian utama: Bab I-V sesuai pendekatan (kuatitatif / kualitatif /
    rancangan-desain produk) lengkap dengan sub-bab resmi + catatan pengisian.
  - Bagian akhir: Daftar Pustaka dan Lampiran.

Format yang diterapkan otomatis:
  - Kertas A4, margin atas 4 cm, kiri 4 cm, bawah 3 cm, kanan 3 cm.
  - Font Arial 12 pt; spasi 2 (double) untuk teks; justify; indentasi baris
    pertama 1,27 cm (ketukan ke-7); spasi 1 untuk abstrak, tabel/gambar, kutipan.
  - Judul bab (Heading 1) di tengah halaman baru, kapital; sub-bab (Heading 2)
    bernomor angka Arab bertingkat dengan tab; judul tanpa titik akhir.
  - Nomor halaman: bagian awal = angka Romawi kecil di bawah tengah;
    isi = angka Arab di kanan atas, kecuali halaman pertama tiap bab di
    bawah tengah (different first page).
  - Sampul: judul Arial 18 pt; "Oleh"/Nama/NIM 14 pt; blok prodi-tahun 16 pt;
    spasi 1,15; logo PNB 4 x 4 cm berupa placeholder (isi manual).
  - Abstrak: 1 spasi, satu halaman, placeholder pengingat batas 200 kata &
    kata kunci maksimal 5 kata.

Pemakaian:
  uv run --with python-docx scripts/buat_naskah_docx.py \
      --pendekatan kuantitatif --judul "JUDUL TUGAS AKHIR" \
      --nama "Nama Mahasiswa" --nim "2215713001" --tahun 2026 \
      --output naskah.docx

Tanpa uv: pip install python-docx lalu python3 buat_naskah_docx.py ...
"""

from __future__ import annotations

import argparse
import datetime as _dt
import re
import sys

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

FONT = "Arial"
PRODI = "Administrasi Bisnis"
JURUSAN = "Administrasi Bisnis"
INSTITUSI = "Politeknik Negeri Bali"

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
    if pendekatan == "kuantitatif":
        terdahulu = (
            "Sertakan minimal 3 penelitian terdahulu dari jurnal bereputasi dalam 5 tahun terakhir; "
            "sajikan sistematis dan bandingkan dengan penelitian ini dalam bentuk tabel mapping."
        )
    else:
        terdahulu = (
            "Sertakan minimal 5 penelitian terdahulu dari jurnal bereputasi dalam 5 tahun terakhir; "
            "sajikan secara naratif dan sistematis untuk memperkuat teori."
        )
    return (
        "[Tulis landasan teori yang relevan dengan judul, rumusan masalah, dan tujuan penelitian. "
        "Gunakan buku terbitan 5 tahun terakhir (atau 10 tahun jika tidak ada edisi revisi) dan "
        "jurnal ilmiah. " + terdahulu + "]"
    )


PLACEHOLDER_2_2 = (
    "[Tulis kerangka pemikiran penelitian: alur logis berdasarkan teori dan penelitian terdahulu "
    "untuk memahami masalah dan mencapai tujuan; sajikan naratif hubungan antarvariabel/unsur "
    "penelitian dan/atau bagan/diagram.]"
)
PLACEHOLDER_2_3 = (
    "[Tulis hipotesis penelitian sebagai jawaban sementara yang disimpulkan dari tinjauan pustaka "
    "dan tujuan penelitian. Satu hipotesis minimal didukung 3 penelitian terdahulu dengan hasil "
    "yang mendukung hipotesis tersebut.]"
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
    "temuan unik/perbedaan; uraikan relevansi hasil terhadap praktik nyata di bidang administrasi "
    "bisnis. Harus logis, kritis, dan mendalam.]"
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
                ("2.3", "Hipotesis Penelitian", PLACEHOLDER_2_3),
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

def force_rfonts(rpr, name: str = FONT) -> None:
    """Memaksa rFonts (ascii/hAnsi/eastAsia/cs) dan menghapus atribut theme."""
    rfonts = rpr.get_or_add_rFonts()
    for attr in ("asciiTheme", "hAnsiTheme", "eastAsiaTheme", "cstheme"):
        key = qn("w:" + attr)
        if key in rfonts.attrib:
            del rfonts.attrib[key]
    for attr in ("ascii", "hAnsi", "eastAsia", "cs"):
        rfonts.set(qn("w:" + attr), name)


def style_font(style, *, size: int = 12, bold: bool = False, italic: bool = False) -> None:
    style.font.name = FONT
    style.font.size = Pt(size)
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
    size: int = 12,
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

    normal = styles["Normal"]
    style_font(normal, size=12, bold=False, italic=False)
    pf = normal.paragraph_format
    pf.line_spacing = 1.0
    pf.space_before = Pt(0)
    pf.space_after = Pt(0)
    pf.alignment = WD_ALIGN_PARAGRAPH.LEFT

    # Heading 1 = judul bab: rata tengah, kapital, hitam, Arial 12, bold
    h1 = styles["Heading 1"]
    style_font(h1, size=12, bold=True, italic=False)
    pf = h1.paragraph_format
    pf.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pf.line_spacing = 2.0
    pf.first_line_indent = Cm(0)
    pf.left_indent = Cm(0)
    pf.space_before = Pt(0)
    pf.space_after = Pt(0)
    pf.keep_with_next = True

    # Heading 2 = sub-bab: kiri, Arial 12 bold, hitam, nomor + tab
    h2 = styles["Heading 2"]
    style_font(h2, size=12, bold=True, italic=False)
    pf = h2.paragraph_format
    pf.alignment = WD_ALIGN_PARAGRAPH.LEFT
    pf.line_spacing = 2.0
    pf.first_line_indent = Cm(0)
    pf.left_indent = Cm(0)
    pf.space_before = Pt(0)
    pf.space_after = Pt(0)
    pf.keep_with_next = True
    pf.tab_stops.add_tab_stop(Cm(1.27))

    # Style khusus
    add_style(
        doc,
        "Isi Naskah",
        align=WD_ALIGN_PARAGRAPH.JUSTIFY,
        line_spacing=2.0,
        first_line=Cm(1.27),
    )
    add_style(
        doc,
        "Isi Awal",
        align=WD_ALIGN_PARAGRAPH.JUSTIFY,
        line_spacing=1.15,
        first_line=Cm(0),
    )
    add_style(
        doc,
        "Isi Awal Kiri",
        align=WD_ALIGN_PARAGRAPH.LEFT,
        line_spacing=1.15,
        first_line=Cm(0),
    )
    add_style(
        doc,
        "Judul Awal",
        align=WD_ALIGN_PARAGRAPH.CENTER,
        line_spacing=1.15,
        first_line=Cm(0),
        bold=True,
        keep_with_next=True,
    )
    add_style(
        doc,
        "Abstrak",
        align=WD_ALIGN_PARAGRAPH.JUSTIFY,
        line_spacing=1.0,
        first_line=Cm(0),
    )
    add_style(
        doc,
        "Tengah",
        align=WD_ALIGN_PARAGRAPH.CENTER,
        line_spacing=1.15,
        first_line=Cm(0),
    )
    add_style(
        doc,
        "Kanan",
        align=WD_ALIGN_PARAGRAPH.RIGHT,
        line_spacing=1.15,
        first_line=Cm(0),
    )


def set_run(run, *, size: int = 12, bold: bool = False, italic: bool = False):
    run.font.name = FONT
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = RGBColor(0, 0, 0)
    force_rfonts(run._element.get_or_add_rPr())
    return run


def add_text(doc, text: str, style: str, *, page_break_before: bool = False, size: int = 12,
             bold: bool = False, italic: bool = False):
    p = doc.add_paragraph(style=style)
    if text:
        set_run(p.add_run(text), size=size, bold=bold, italic=italic)
    if page_break_before:
        p.paragraph_format.page_break_before = True
    return p


def add_centered_custom(doc, text: str, *, size: int = 12, bold: bool = False,
                        spacing: float = 1.15, align=WD_ALIGN_PARAGRAPH.CENTER,
                        space_before: float = 0, space_after: float = 0,
                        page_break_before: bool = False):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.alignment = align
    pf.line_spacing = spacing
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
    section.top_margin = Cm(4)
    section.left_margin = Cm(4)
    section.bottom_margin = Cm(3)
    section.right_margin = Cm(3)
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
    set_run(run, size=12)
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
    set_run(run, size=12)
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

def add_cover(doc, *, judul: str, nama: str, nim: str, tahun: str) -> None:
    # Judul dibiarkan membungkus otomatis (rata tengah). Untuk "segitiga terbaik",
    # pengguna dapat menambahkan line break manual di Word.
    add_centered_custom(doc, judul, size=18, bold=True, spacing=1.15)
    add_centered_custom(
        doc,
        "[Sisipkan Logo PNB di sini - diameter 4 x 4 cm, hitam putih]",
        size=12, bold=False, spacing=1.15, space_before=42, space_after=42,
    )
    add_centered_custom(doc, "Oleh", size=14, bold=False, spacing=1.15)
    add_centered_custom(doc, nama, size=14, bold=True, spacing=1.15)
    add_centered_custom(doc, f"NIM {nim}", size=14, bold=True, spacing=1.15)
    block = [
        f"PROGRAM STUDI {PRODI.upper()}",
        f"JURUSAN {JURUSAN.upper()}",
        INSTITUSI.upper(),
        "BADUNG",
        str(tahun),
    ]
    for i, line in enumerate(block):
        add_centered_custom(
            doc, line, size=16, bold=True, spacing=1.15,
            space_before=110 if i == 0 else 0,
        )


def add_halaman_judul(doc, *, judul: str, nama: str, nim: str, tahun: str) -> None:
    add_centered_custom(doc, judul, size=18, bold=True, spacing=1.15)
    add_centered_custom(
        doc,
        "Untuk Memenuhi Persyaratan Dalam Memperoleh",
        size=12, spacing=1.15, space_before=24,
    )
    add_centered_custom(
        doc,
        "Gelar DIII (Diploma Tiga) Program Studi Administrasi Bisnis",
        size=12, spacing=1.15,
    )
    add_centered_custom(
        doc,
        "[Sisipkan Logo PNB di sini - diameter 4 x 4 cm, berwarna]",
        size=12, spacing=1.15, space_before=36, space_after=36,
    )
    add_centered_custom(doc, "Oleh", size=14, spacing=1.15)
    add_centered_custom(doc, nama, size=14, bold=True, spacing=1.15)
    add_centered_custom(doc, f"NIM {nim}", size=14, bold=True, spacing=1.15)
    block = [
        f"PROGRAM STUDI {PRODI.upper()}",
        f"JURUSAN {JURUSAN.upper()}",
        INSTITUSI.upper(),
        "BADUNG",
        str(tahun),
    ]
    for i, line in enumerate(block):
        add_centered_custom(
            doc, line, size=16, bold=True, spacing=1.15,
            space_before=88 if i == 0 else 0,
        )


def add_pernyataan_keaslian(doc, *, judul: str, nama: str, nim: str, tahun: str) -> None:
    add_text(doc, "SURAT PERNYATAAN KEASLIAN KARYA TUGAS AKHIR *)", "Judul Awal", page_break_before=True)
    add_blank(doc, spacing=1.15)
    add_text(doc, "Yang bertanda tangan di bawah ini:", "Isi Awal Kiri")
    for label, val in (("Nama", nama), ("NIM", nim), ("Prodi/Jurusan", f"{PRODI}/{JURUSAN}")):
        add_text(doc, f"{label:<18}: {val}", "Isi Awal Kiri")
    add_blank(doc, spacing=1.15)
    add_text(doc, "Dengan ini menyatakan bahwa naskah Tugas Akhir saya dengan judul:", "Isi Awal")
    add_text(doc, f"\u201c{judul}\u201d", "Isi Awal")
    add_text(
        doc,
        "adalah memang benar asli karya saya. Dengan ini saya juga menyatakan bahwa dalam naskah "
        "Tugas Akhir ini tidak terdapat karya orang lain yang pernah diajukan untuk memperoleh "
        "gelar di suatu perguruan tinggi, dan atau sepanjang pengetahuan saya juga tidak terdapat "
        "karya atau pendapat yang pernah ditulis atau diterbitkan oleh orang lain, kecuali yang "
        "secara tertulis diacu dalam naskah Tugas Akhir ini dan disebutkan pada daftar pustaka.",
        "Isi Awal",
    )
    add_text(
        doc,
        "Bilamana di kemudian hari ditemukan ketidaksesuaian dengan pernyataan ini, maka saya "
        "bersedia dituntut dan menerima sanksi akademis dalam bentuk apapun.",
        "Isi Awal",
    )
    add_blank(doc, spacing=1.0)
    add_text(doc, f"Badung, .............................. {tahun}", "Kanan")
    add_text(doc, "Yang menyatakan,", "Kanan")
    add_blank(doc, spacing=1.0)
    add_text(doc, "[tempel materai Rp10.000]", "Kanan")
    add_blank(doc, spacing=1.0)
    add_text(doc, nama, "Kanan")
    add_text(doc, nim, "Kanan")
    add_blank(doc, spacing=1.0)
    add_text(doc, "*) Catatan: Lembar ini diletakkan sebelum halaman pengesahan.", "Isi Awal Kiri", italic=True)


def add_persetujuan_pengesahan(doc) -> None:
    add_text(doc, "LEMBAR PERSETUJUAN DAN PENGESAHAN", "Judul Awal", page_break_before=True)
    add_blank(doc, spacing=1.15)
    add_text(
        doc,
        "[Halaman ini menggunakan Form 4 - Lembar Persetujuan dan Pengesahan yang digenerate "
        "secara otomatis oleh sistem SINTARA setelah naskah Tugas Akhir disetujui oleh dosen "
        "pembimbing. Unduh form tersebut di akun SINTARA (https://sintara.pnb.ac.id), lalu "
        "sisipkan menggantikan halaman ini.]",
        "Isi Awal",
        italic=True,
    )


def add_prakata(doc, *, nama: str, tahun: str) -> None:
    add_text(doc, "PRAKATA", "Judul Awal", page_break_before=True)
    add_blank(doc, spacing=1.15)
    add_text(doc, "Om Swastyastu,", "Isi Awal Kiri")
    add_text(
        doc,
        "[Tulis prakata secara ringkas (1-2 halaman): latar belakang, tujuan penulisan, dan "
        "ucapan terima kasih kepada pihak-pihak yang telah membantu penyusunan Tugas Akhir.]",
        "Isi Naskah",
    )
    add_text(doc, "Om Santih Santih Santih Om.", "Isi Awal Kiri")
    add_blank(doc, spacing=1.0)
    add_text(doc, f"Badung, .............................. {tahun}", "Kanan")
    add_text(doc, "Penulis,", "Kanan")
    add_blank(doc, spacing=1.0)
    add_text(doc, nama, "Kanan")


def add_abstrak(doc) -> None:
    add_text(doc, "ABSTRAK", "Judul Awal", page_break_before=True)
    add_blank(doc, spacing=1.15)
    add_text(
        doc,
        "[Tulis abstrak dalam bahasa Indonesia: memuat judul TA, perumusan masalah, tujuan "
        "penelitian, metode penelitian, dan hasil penelitian. Ketentuan: satu halaman, maksimal "
        "200 kata, satu spasi, tanpa paragraf (satu blok teks), tanpa mencantumkan rumus/"
        "persamaan statistik. Hapus teks petunjuk ini setelah selesai.]",
        "Abstrak",
    )
    add_blank(doc, spacing=1.0)
    add_text(doc, "Kata kunci: [kata kunci 1], [kata kunci 2], [maksimal 5 kata]", "Abstrak")

    add_text(doc, "ABSTRACT", "Judul Awal", page_break_before=True)
    add_blank(doc, spacing=1.15)
    add_text(
        doc,
        "[Write the English abstract here: state the title, research problem, research objective, "
        "method, and results. Requirements: one page, maximum 200 words, single spacing, no "
        "paragraph breaks, no statistical formulas/equations. Delete this instruction text when "
        "finished.]",
        "Abstrak",
    )
    add_blank(doc, spacing=1.0)
    add_text(doc, "Keywords: [keyword 1], [keyword 2], [maximum 5 words]", "Abstrak")


def add_daftar_awal(doc) -> None:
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
    add_blank(doc, spacing=1.15)
    add_text(
        doc,
        "[Belum ada tabel. Susun daftar tabel secara runut beserta nomor halaman; penomoran "
        "tabel mengikuti letak bab: Tabel 3.1 = tabel pertama di Bab III (lihat Form 7). Hapus "
        "catatan ini setelah daftar diisi.]",
        "Isi Awal",
    )

    add_text(doc, "DAFTAR GAMBAR", "Judul Awal", page_break_before=True)
    add_blank(doc, spacing=1.15)
    add_text(
        doc,
        "[Belum ada gambar. Susun daftar gambar secara runut beserta nomor halaman; penomoran "
        "gambar mengikuti letak bab: Gambar 4.1 = gambar pertama di Bab IV (lihat Form 7). Hapus "
        "catatan ini setelah daftar diisi.]",
        "Isi Awal",
    )

    add_text(doc, "DAFTAR LAMPIRAN", "Judul Awal", page_break_before=True)
    add_blank(doc, spacing=1.15)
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
    set_run(r1, size=12, bold=True)
    r1.add_break(WD_BREAK.LINE)
    r2 = p.add_run(bab["judul"])
    set_run(r2, size=12, bold=True)
    for num, title, placeholder in bab["subbab"]:
        doc.add_paragraph(style="Heading 2").add_run(f"{num}\t{title}")
        # Pastikan run Heading 2 memakai font Arial (style sudah mengatur)
        doc.add_paragraph(placeholder, style="Isi Naskah")


def add_back_matter(doc) -> None:
    # Daftar Pustaka
    p = doc.add_paragraph(style="Heading 1")
    set_run(p.add_run("DAFTAR PUSTAKA"), size=12, bold=True)
    doc.add_paragraph(
        "[Susun Daftar Pustaka sesuai gaya APA yang ditetapkan pedoman (pedoman: APA edisi ke-7) "
        "menggunakan aplikasi manajemen referensi seperti Mendeley, Zotero, atau EndNote. "
        "Cantumkan hanya sumber yang benar-benar dirujuk dalam naskah. Ikuti pola contoh pedoman "
        "untuk setiap jenis sumber (buku, jurnal, e-book, prosiding, regulasi, skripsi, website, "
        "dll.). Hapus teks petunjuk ini setelah selesai.]",
        style="Isi Awal",
    )
    # Lampiran
    p2 = doc.add_paragraph(style="Heading 1")
    p2.paragraph_format.page_break_before = True
    set_run(p2.add_run("LAMPIRAN"), size=12, bold=True)
    doc.add_paragraph(
        "[Lampirkan data pendukung: kuesioner, pedoman wawancara, dokumentasi, hasil olahan data, "
        "desain produk, foto kegiatan, lembar kontrol bimbingan, dan salinan Form 8 (bila "
        "digunakan). Hapus teks petunjuk ini setelah selesai.]",
        style="Isi Awal",
    )


def set_core_properties(doc, *, judul: str, nama: str, pendekatan: str) -> None:
    cp = doc.core_properties
    cp.title = f"Kerangka Tugas Akhir - {judul}"
    cp.author = nama if not nama.startswith("[") else ""
    cp.subject = f"Pedoman TA 2026 - Prodi D3 Administrasi Bisnis PNB - pendekatan {pendekatan}"
    cp.comments = (
        "Dibuat dengan scripts/buat_naskah_docx.py (skill pedoman-ta-pnb). "
        "Isi placeholder, logo, Form 4/5 dari SINTARA, materai, dan periksa tata letak di Word."
    )


def build_document(*, pendekatan: str, judul: str, nama: str, nim: str, tahun: str):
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


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Buat kerangka naskah Tugas Akhir (.docx) sesuai Pedoman TA 2026 "
                    "Prodi D3 Administrasi Bisnis, Politeknik Negeri Bali.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "Contoh:\n"
            "  uv run --with python-docx scripts/buat_naskah_docx.py \\\n"
            "      --pendekatan kuantitatif --judul \"PENGARUH KUALITAS LAYANAN TERHADAP KEPUASAN PELANGGAN\" \\\n"
            "      --nama \"Nama Mahasiswa\" --nim \"2215713001\" --tahun 2026 --output naskah.docx\n"
        ),
    )
    parser.add_argument("--pendekatan", required=True, type=normalize_pendekatan,
                        help="kuantitatif | kualitatif | produk (rancangan/desain produk)")
    parser.add_argument("--judul", default="[JUDUL TUGAS AKHIR]", help="Judul Tugas Akhir")
    parser.add_argument("--nama", default="[Nama Mahasiswa]", help="Nama mahasiswa")
    parser.add_argument("--nim", default="[NIM]", help="NIM mahasiswa")
    parser.add_argument("--tahun", default=str(_dt.date.today().year),
                        help="Tahun pada sampul/halaman judul (default: tahun ini)")
    parser.add_argument("--output", default="Naskah_Tugas_Akhir.docx",
                        help="Nama file .docx keluaran (default: Naskah_Tugas_Akhir.docx)")
    args = parser.parse_args(argv)

    judul = re.sub(r"\s+", " ", args.judul).strip() or "[JUDUL TUGAS AKHIR]"
    if judul != "[JUDUL TUGAS AKHIR]":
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
    )
    doc.save(output)

    print("Berhasil membuat kerangka naskah Tugas Akhir:")
    print(f"  File        : {output}")
    print(f"  Pendekatan  : {args.pendekatan}")
    print(f"  Judul       : {judul}")
    print(f"  Nama / NIM  : {args.nama} / {args.nim}")
    print(f"  Tahun       : {args.tahun}")
    print()
    print("Yang sudah diatur otomatis:")
    print("  - A4; margin atas 4 cm, kiri 4 cm, bawah 3 cm, kanan 3 cm; Arial 12 pt.")
    print("  - Spasi 2 (double), justify, indentasi baris pertama 1,27 cm; abstrak spasi 1.")
    print("  - Judul bab (Heading 1) & sub-bab bernomor (Heading 2) sesuai sistematika.")
    print("  - Nomor halaman: romawi kecil bawah tengah (bagian awal); angka Arab kanan atas")
    print("    untuk isi, kecuali halaman pertama tiap bab di bawah tengah.")
    print("  - Sampul & halaman judul: judul 18 pt, Oleh/Nama/NIM 14 pt, blok prodi 16 pt.")
    print()
    print("Yang perlu Anda lakukan di Microsoft Word:")
    print("  1. Buka file, aktifkan editing view, lalu ganti placeholder [ ... ] dengan isi naskah.")
    print("  2. Sisipkan logo PNB 4 x 4 cm (hitam putih di sampul, berwarna di halaman judul)")
    print("     menggantikan teks placeholder logo.")
    print("  3. Klik kanan Daftar Isi -> Update Field (F9) untuk memperbarui daftar isi.")
    print("  4. Ganti halaman Persetujuan & Pengesahan dengan Form 4 unduhan SINTARA; Form 5")
    print("     diunduh setelah ujian; tempel materai Rp10.000 pada Form 3.")
    print("  5. Lengkapi Daftar Tabel/Gambar/Lampiran, Daftar Pustaka, dan periksa tata letak.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
