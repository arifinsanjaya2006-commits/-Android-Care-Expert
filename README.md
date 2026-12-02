# Android Care Expert — Sistem Pakar Diagnosis Awal Kerusakan Android

## 1. Deskripsi dan Identitas
Android Care Expert adalah aplikasi web prototype untuk membantu mengenali dugaan awal masalah smartphone Android berdasarkan gejala yang dipilih pengguna.

- **Nama aplikasi:** Android Care Expert
- **Domain:** Diagnosis awal kerusakan smartphone Android
- **Metode inferensi:** Forward Chaining
- **Pembuat:** [Isi nama]
- **NIM:** [Isi NIM]

> Aplikasi ini bersifat edukatif dan bukan diagnosis teknis yang pasti. Merek dan model Android berbeda-beda sehingga hasil perlu diverifikasi teknisi.

## 2. Teknologi dan Cara Menjalankan
Persyaratan: Python 3.10+ dan Streamlit.

```bash
python -m venv .venv
```
Aktifkan:
- Windows: `.venv\Scripts\activate`
- macOS/Linux: `source .venv/bin/activate`

Install dan jalankan:
```bash
pip install -r requirements.txt
streamlit run app.py
```

## 3. Basis Pengetahuan (Knowledge Base)
Fakta gejala A01–A20 dan aturan IF–THEN disimpan di `knowledge_base/rules.py`.

| Kode | Kondisi IF | Kesimpulan THEN |
|---|---|---|
| R01 | A01 dan A02 | D01 — baterai/pengelolaan daya |
| R02 | A01 dan A03 | D01 — baterai/pengelolaan daya |
| R03 | A03 dan A04 | D01 — baterai/pengelolaan daya |
| R04 | A05 dan A06 | D02 — layar/digitizer |
| R05 | A05 dan A07 | D02 — layar/digitizer |
| R06 | A08 dan A09 | D03 — jalur pengisian daya |
| R07 | A08 dan A10 | D03 — jalur pengisian daya |
| R08 | A11 dan A12 | D04 — speaker/mikrofon |
| R09 | A11 dan A13 | D04 — speaker/mikrofon |
| R10 | A14 dan A15 | D05 — konektivitas nirkabel |
| R11 | A16 dan A17 | D06 — sistem/aplikasi/penyimpanan |
| R12 | A16 dan A18 | D06 — sistem/aplikasi/penyimpanan |
| R13 | A19 dan A20 | D07 — kamera |

**Catatan sumber:** aturan pada prototype ini adalah contoh basis pengetahuan untuk demonstrasi akademik, bukan hasil wawancara teknisi atau standar diagnosis resmi. Validasi gejala dan aturan dengan teknisi atau referensi tepercaya sebelum penggunaan nyata. Cantumkan sumber rujukan yang benar-benar digunakan.

## 4. Metode Inferensi dan Contoh Perhitungan
Forward Chaining memulai proses dari fakta yang dipilih pengguna. Mesin memeriksa setiap aturan. Aturan aktif jika semua gejala pada bagian IF tersedia dalam fakta, lalu kesimpulan THEN dihasilkan.

Contoh:
1. Pengguna memilih A01 (baterai cepat berkurang).
2. Pengguna memilih A02 (perangkat cepat panas saat penggunaan ringan).
3. Mesin memeriksa R01: A01 dan A02 terpenuhi.
4. R01 aktif dan menghasilkan D01 (dugaan masalah baterai atau pengelolaan daya).
5. Aplikasi menampilkan kesimpulan dan alasan aturan aktif.

Jumlah aturan aktif hanya dipakai untuk mengurutkan hasil, bukan sebagai probabilitas atau persentase kepastian.

## 5. Explanation Facility
Aplikasi menampilkan gejala yang dipilih, dugaan diagnosis, aturan aktif, gejala pendukung, dan saran pemeriksaan awal. Jika tidak ada aturan yang cocok, aplikasi menyampaikan bahwa basis pengetahuan belum memiliki aturan untuk kombinasi tersebut.

## 6. Skenario Pengujian
Jalankan pengujian dengan `python -m unittest discover -s tests`.

| No. | Input | Hasil yang diharapkan |
|---|---|---|
| 1 | A01, A02 | D01; R01 aktif |
| 2 | A01, A03 | D01; R02 aktif |
| 3 | A05, A06 | D02; R04 aktif |
| 4 | A05, A07 | D02; R05 aktif |
| 5 | A08, A09 | D03; R06 aktif |
| 6 | A11, A12 | D04; R08 aktif |
| 7 | A14, A15 | D05; R10 aktif |
| 8 | A16, A17 | D06; R11 aktif |
| 9 | A01 saja | Tidak ada aturan aktif |
| 10 | A19, A20 | D07; R13 aktif |

Status kesesuaian dinyatakan cocok apabila keluaran program sama dengan hasil yang diharapkan. Pengujian ini memeriksa implementasi terhadap aturan prototype, bukan validitas diagnosis dunia nyata.

## Struktur Direktori
```text
sistem_pakar_android/
├── app.py
├── README.md
├── requirements.txt
├── knowledge_base/
│   ├── __init__.py
│   └── rules.py
├── engine/
│   ├── __init__.py
│   └── inference_engine.py
└── tests/
    └── test_engine.py
```
