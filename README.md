# Harga Pangan Harian

Arsip harga pangan rata-rata nasional tingkat konsumen di Indonesia, satu berkas CSV per hari di folder [`data/`](data).

<!-- harga:awal -->
Data terakhir: **2027-01-02**

| Komoditas | Harga | Perubahan |
| --- | ---: | ---: |
| Beras Premium | Rp16.081/kg | -0.72% |
| Beras Medium | Rp13.841/kg | -0.29% |
| Beras SPHP | Rp12.447/kg | -0.56% |
| Beras Medium Non SPHP | Rp14.488/kg | +0.06% |
| Beras Khusus (Lokal) | Rp15.596/kg | -10.13% |
| Jagung Tk Peternak | Rp7.626/kg | +7.62% |
| Kedelai Biji Kering (Impor) | Rp12.305/kg | -1.33% |
| Bawang Merah | Rp38.757/kg | -5.97% |
| Bawang Putih Bonggol | Rp36.472/kg | -1.85% |
| Cabai Merah Keriting | Rp75.857/kg | -6.81% |
| Cabai Merah Besar | Rp61.062/kg | -13.69% |
| Daging Sapi Murni | Rp144.523/kg | -2.83% |
| Cabai Rawit Merah | Rp83.729/kg | -13.32% |
| Daging Ayam Ras | Rp39.823/kg | -1.56% |
| Telur Ayam Ras | Rp29.719/kg | -4.30% |
| Gula Konsumsi | Rp19.689/kg | -4.64% |
| Minyak Goreng Kemasan | Rp22.668/liter | -1.96% |
| Minyak Goreng Curah | Rp19.086/liter | -1.76% |
| Tepung Terigu (Curah) | Rp10.330/kg | -3.23% |
| Minyakita | Rp16.772/liter | -2.01% |
| Tepung Terigu Kemasan | Rp13.234/kg | -3.61% |
| Ikan Kembung | Rp47.565/kg | -1.45% |
| Ikan Tongkol | Rp42.462/kg | +8.73% |
| Ikan Bandeng | Rp37.915/kg | -3.95% |
| Garam Konsumsi | Rp11.598/kg | -1.34% |
| Daging Kerbau Beku (Impor Luar Negeri) | Rp124.000/kg | -4.62% |
| Daging Kerbau Segar (Lokal) | Rp145.000/kg | -3.33% |

```mermaid
xychart-beta
  title "Beras Medium (Rp)"
  x-axis ["12-28", "12-29", "01-01", "01-02"]
  line [13816, 13797, 13881, 13841]
```

```mermaid
xychart-beta
  title "Telur Ayam Ras (Rp)"
  x-axis ["12-28", "12-29", "01-01", "01-02"]
  line [29101, 29124, 31053, 29719]
```

```mermaid
xychart-beta
  title "Cabai Merah Keriting (Rp)"
  x-axis ["12-28", "12-29", "01-01", "01-02"]
  line [87765, 85416, 81397, 75857]
```
<!-- harga:akhir -->

## Cara kerja

`harian.cmd` mengambil data lewat `ambil.py`, lalu membuat commit dan push. Skrip ini dijalankan dari komputer di Indonesia karena server sumber tidak bisa dihubungi dari runner GitHub Actions. GitHub Actions hanya menjalankan tes. **Commit berawalan `data:` dibuat otomatis**, hanya bila ada data baru. Harga hari sebelumnya ikut diperbarui bila sumbernya merevisi.

Kolom CSV: `id`, `komoditas`, `satuan`, `harga` (rupiah).

[`terbaru.json`](terbaru.json) berisi harga terakhir per `id` komoditas. Berkas ini dipakai oleh [Dapur Hemat](https://github.com/AlAfif19/dapur-hemat).

## Menjalankan sendiri

Cukup Python 3, tanpa dependensi tambahan.

```bash
python ambil.py
python -m unittest
```

## Sumber data

[Panel Harga Pangan, Badan Pangan Nasional](https://panelharga.badanpangan.go.id/). Repo ini bukan proyek resmi Bapanas. Untuk keperluan resmi, rujuk langsung ke sumbernya.
