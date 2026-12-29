# Harga Pangan Harian

Arsip harga pangan rata-rata nasional tingkat konsumen di Indonesia, satu berkas CSV per hari di folder [`data/`](data).

<!-- harga:awal -->
Data terakhir: **2026-12-29**

| Komoditas | Harga | Perubahan |
| --- | ---: | ---: |
| Beras Premium | Rp16.377/kg | +0.09% |
| Beras Medium | Rp13.797/kg | -0.14% |
| Beras SPHP | Rp12.468/kg | +0.02% |
| Beras Medium Non SPHP | Rp14.676/kg | -0.09% |
| Beras Khusus (Lokal) | Rp16.884/kg | +0.49% |
| Jagung Tk Peternak | Rp7.583/kg | +0.05% |
| Kedelai Biji Kering (Impor) | Rp12.402/kg | +0.10% |
| Bawang Merah | Rp39.601/kg | +0.26% |
| Bawang Putih Bonggol | Rp36.131/kg | -0.40% |
| Cabai Merah Keriting | Rp85.416/kg | -2.68% |
| Cabai Merah Besar | Rp73.360/kg | -1.70% |
| Daging Sapi Murni | Rp147.762/kg | +0.40% |
| Cabai Rawit Merah | Rp92.450/kg | -2.33% |
| Daging Ayam Ras | Rp40.230/kg | -0.17% |
| Telur Ayam Ras | Rp29.124/kg | +0.08% |
| Gula Konsumsi | Rp19.613/kg | +0.16% |
| Minyak Goreng Kemasan | Rp23.002/liter | -0.25% |
| Minyak Goreng Curah | Rp18.866/liter | -0.03% |
| Tepung Terigu (Curah) | Rp10.542/kg | +0.59% |
| Minyakita | Rp16.757/liter | -0.19% |
| Tepung Terigu Kemasan | Rp13.451/kg | -0.04% |
| Ikan Kembung | Rp47.118/kg | -0.59% |
| Ikan Tongkol | Rp38.255/kg | -0.46% |
| Ikan Bandeng | Rp37.797/kg | +0.06% |
| Garam Konsumsi | Rp11.681/kg | +0.55% |
| Daging Kerbau Beku (Impor Luar Negeri) | Rp119.816/kg | -0.37% |
| Daging Kerbau Segar (Lokal) | Rp150.111/kg | +0.00% |

```mermaid
xychart-beta
  title "Beras Medium (Rp)"
  x-axis ["12-28", "12-29"]
  line [13816, 13797]
```

```mermaid
xychart-beta
  title "Telur Ayam Ras (Rp)"
  x-axis ["12-28", "12-29"]
  line [29101, 29124]
```

```mermaid
xychart-beta
  title "Cabai Merah Keriting (Rp)"
  x-axis ["12-28", "12-29"]
  line [87765, 85416]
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
