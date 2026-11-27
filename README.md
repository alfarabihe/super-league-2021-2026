<div align="center">

![BRI Data Super League](BRI%20Data%20Super%20League%20Banner.png)

# Klasemen Super League Indonesia 2021/22 – 2025/26

Pipeline *scraping* dan dataset klasemen akhir lima musim Super League (Liga 1) Indonesia dari FotMob.

[![License: MIT](https://img.shields.io/badge/License-MIT-brightgreen.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org)
[![pandas](https://img.shields.io/badge/pandas-150458?logo=pandas&logoColor=white)](https://pandas.pydata.org)
[![Sumber Data](https://img.shields.io/badge/Sumber_Data-FotMob-blue)](https://www.fotmob.com/leagues/8983/overview/super-league)
[![X](https://img.shields.io/badge/X-Share-black?logo=x)](https://twitter.com/intent/tweet?text=Klasemen%20Super%20League%20Indonesia%202021%2F22%20-%202025%2F26&url=https://github.com/alfarabihe/super-league-2021-2026&hashtags=SuperLeague,Liga1,DataScience)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Share-0A66C2?logo=linkedin&logoColor=white)](https://www.linkedin.com/sharing/share-offsite/?url=https%3A%2F%2Fgithub.com%2Falfarabihe%2Fsuper-league-2021-2026)

</div>

## 📖 Deskripsi

Repositori ini mengambil klasemen akhir Super League Indonesia untuk lima musim (2021/22 sampai 2025/26) dari endpoint internal FotMob, merapikannya menjadi satu CSV per musim, dan memvalidasi konsistensi aritmetikanya. Setiap CSV memuat 18 tim dengan 34 pertandingan per tim.

- Pengambilan data otomatis per musim dengan jeda antar *request*.
- JSON mentah disimpan terpisah dari data olahan.
- Pengurangan poin akibat sanksi dicatat pada kolom tersendiri.
- Validasi `PL = W + D + L`, `GD = GF − GA`, dan `PTS = 3W + D + Deduction`.

## 🏆 Ringkasan Data

Peringkat pertama pada klasemen akhir tiap musim:

| Musim | Peringkat 1 | Poin | Peringkat 2 | Poin |
|---|---|---|---|---|
| 2021/22 | Bali United FC | 75 | Persib Bandung | 69 |
| 2022/23 | PSM Makassar | 75 | Persija Jakarta | 66 |
| 2023/24 | Borneo Samarinda | 70 | Persib Bandung | 62 |
| 2024/25 | Persib Bandung | 69 | Dewa United FC | 61 |
| 2025/26 | Persib Bandung | 79 | Borneo Samarinda | 79 |

Pada 2025/26 Persib dan Borneo sama-sama 79 poin; urutan mengikuti aturan *tie-break* kompetisi sebagaimana dikembalikan FotMob.

Pengurangan poin akibat sanksi Komdis PSSI:

| Musim | Tim | Deduction | PTS akhir |
|---|---|---|---|
| 2021/22 | Persipura Jayapura | −3 | 36 |
| 2024/25 | PSS Sleman | −3 | 34 |

## 📂 Struktur Repositori

```
super-league-2021-2026/
├── BRI Data Super League Banner.png
├── LICENSE                  # MIT
├── requirements.txt
├── notebooks/
│   └── 01_scrap_klasemen.ipynb   # Menjalankan pipeline, melihat hasil, validasi
├── outputs/
│   ├── README.md                 # Kamus data dan catatan sanksi
│   ├── raw/                      # JSON mentah (dihasilkan saat dijalankan, tidak di-commit)
│   └── processed/                # klasemen_super_league_<musim>.csv
└── src/
    ├── config.py                 # Path, sumber data, musim, pemetaan kolom
    ├── fetch.py                  # Pengambilan JSON satu musim
    ├── parse.py                  # JSON → DataFrame klasemen
    └── pipeline.py               # Orkestrasi semua musim
```

## 🗂️ Skema Data

| Kolom | Keterangan |
|---|---|
| `#` | Posisi di klasemen |
| `Team` | Nama tim |
| `PL` / `W` / `D` / `L` | Main / menang / seri / kalah |
| `GF` / `GA` | Gol memasukkan / kebobolan |
| `GD` | Selisih gol, bertanda (`+35`, `-3`, `0`) |
| `Deduction` | Pengurangan poin akibat sanksi (`0` atau negatif) |
| `PTS` | Poin akhir, sudah termasuk `Deduction` |

CSV disimpan dengan *encoding* `utf-8-sig`. Penjelasan lengkap ada di [`outputs/README.md`](outputs/README.md).

## ⚙️ Cara Menjalankan

```bash
git clone https://github.com/alfarabihe/super-league-2021-2026.git
cd super-league-2021-2026
pip install -r requirements.txt
```

Dari root proyek:

```bash
python -m src.pipeline
```

Atau melalui notebook (memerlukan `jupyter`), dengan *working directory* `notebooks/`:

```bash
pip install jupyter
jupyter notebook notebooks/01_scrap_klasemen.ipynb
```

Musim, jenis klasemen (`all`, `home`, `away`), *timeout*, dan jeda antar *request* diatur di [`src/config.py`](src/config.py). `run()` mengembalikan daftar musim yang gagal diambil.

## ✅ Validasi

`parse_table` menolak respons yang musimnya tidak sesuai permintaan dan mencetak peringatan bila poin tidak konsisten dengan sanksi. Notebook memeriksa ketiga identitas aritmetika pada setiap CSV; seluruh lima musim lolos. Pemeriksaan ini tidak mendeteksi tim yang tertukar posisinya, sehingga beberapa baris teratas sebaiknya tetap dibandingkan dengan situs FotMob.

## ⚠️ Catatan

- Data berasal dari endpoint internal FotMob yang tidak memiliki jaminan stabilitas dan dapat berubah sewaktu-waktu.
- Data ditujukan untuk penggunaan pribadi atau riset. Periksa ketentuan layanan FotMob sebelum menggunakannya untuk keperluan lain; hak atas data tetap pada pemiliknya.

## 📄 Lisensi

Kode pada repositori ini dirilis di bawah lisensi **MIT**. Lihat berkas [LICENSE](LICENSE) untuk detail lebih lanjut.

© 2026 Al Farabi Haikal El Fadhil
