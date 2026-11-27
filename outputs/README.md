# Klasemen Super League Indonesia 2021/22 - 2025/26

Folder ini berisi hasil scraping klasemen Super League (Liga 1) Indonesia dari FotMob.

## Struktur folder

| Folder | Isi |
|---|---|
| `raw/` | Respons JSON asli dari FotMob, satu file per musim (`raw_2021-2022.json`, dst.) |
| `processed/` | Klasemen yang sudah dirapikan, satu CSV per musim (`klasemen_super_league_2021-2022.csv`, dst.) |

## Kolom pada file CSV

| Kolom | Keterangan |
|---|---|
| `#` | Posisi di klasemen (mengikuti urutan dari FotMob, termasuk aturan tie-break kompetisi) |
| `Team` | Nama tim |
| `PL` | Jumlah pertandingan yang dimainkan |
| `W` | Menang |
| `D` | Seri |
| `L` | Kalah |
| `GF` | Gol memasukkan (*goals for*) |
| `GA` | Kebobolan (*goals against*) |
| `GD` | Selisih gol (`GF - GA`), diformat dengan tanda, misalnya `+35`, `-3`, `0` |
| `Deduction` | Pengurangan poin akibat sanksi (lihat bagian di bawah) |
| `PTS` | Poin akhir resmi, sudah termasuk pengurangan poin |

## Kolom `Deduction`

`Deduction` mencatat poin yang dikurangkan dari sebuah tim akibat sanksi disiplin. Nilainya:

- **`0`** untuk tim yang tidak terkena sanksi (mayoritas baris).
- **Angka negatif** (misalnya `-3`) untuk tim yang poinnya dikurangi.

Nilai ini diambil dari field `deduction` pada data FotMob. Kolom `PTS` adalah poin **setelah** pengurangan, sehingga berlaku:

```
PTS = (3 x W) + D + Deduction
```

Contoh: PSS Sleman 2024/25 menang 11 dan seri 4, sehingga poin sebelum sanksi adalah 3 x 11 + 4 = 37. Dengan `Deduction = -3`, `PTS` menjadi 34.

## Daftar sanksi pengurangan poin

Dari lima musim yang diambil, terdapat dua kasus:

| Musim | Tim | Deduction | PTS akhir | Keterangan |
|---|---|---|---|---|
| 2021/22 | Persipura Jayapura | -3 | 36 | Sanksi Komisi Disiplin (Komdis) PSSI pada Maret 2022, akibat ketidakhadiran tim pada laga tunda melawan Madura United (21 Februari 2022) |
| 2024/25 | PSS Sleman | -3 | 34 | Sanksi Komisi Disiplin (Komdis) PSSI yang diumumkan pada Agustus 2024, sehingga tim memulai musim dengan minus 3 poin |

Musim 2022/23, 2023/24, dan 2025/26 tidak memiliki pengurangan poin.

Keterangan sanksi di atas dirujuk dari pemberitaan media (antara lain Detik Sport, CNN Indonesia, dan situs resmi PSSI/ileague.id). Nilai `-3` pada kedua kasus juga terkonfirmasi di data FotMob.

## Catatan

- Data berasal dari endpoint internal FotMob yang tidak memiliki jaminan stabilitas dan dapat berubah sewaktu-waktu.
- Data ditujukan untuk penggunaan pribadi atau riset. Periksa ketentuan layanan FotMob sebelum menggunakannya untuk keperluan lain.
- Konsistensi data divalidasi dengan memeriksa `PL = W + D + L`, `GD = GF - GA`, dan `PTS = 3W + D + Deduction` untuk setiap tim.