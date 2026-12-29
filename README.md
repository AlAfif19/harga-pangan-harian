# Harga Pangan Harian

Arsip harga pangan rata-rata nasional tingkat konsumen di Indonesia, satu berkas CSV per hari di folder [`data/`](data).

<!-- harga:awal -->
<!-- harga:akhir -->

## Cara kerja

`harian.cmd` mengambil data lewat `ambil.py`, lalu membuat commit dan push. Skrip ini dijalankan dari komputer di Indonesia karena server sumber tidak bisa dihubungi dari runner GitHub Actions. GitHub Actions hanya menjalankan tes. **Commit berawalan `data:` dibuat otomatis**, hanya bila ada data baru. Harga hari sebelumnya ikut diperbarui bila sumbernya merevisi.

Kolom CSV: `id`, `komoditas`, `satuan`, `harga` (rupiah).

## Menjalankan sendiri

Cukup Python 3, tanpa dependensi tambahan.

```bash
python ambil.py
python -m unittest
```

## Sumber data

[Panel Harga Pangan, Badan Pangan Nasional](https://panelharga.badanpangan.go.id/). Repo ini bukan proyek resmi Bapanas. Untuk keperluan resmi, rujuk langsung ke sumbernya.
