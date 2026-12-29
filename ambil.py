"""Ambil harga pangan harian Bapanas, simpan ke data/, perbarui README."""
import csv
import json
import time
import urllib.request
from pathlib import Path

URL = ("https://api-panelhargav2.badanpangan.go.id/api/front/harga-pangan-informasi"
       "?province_id=&city_id=&level_harga_id=3")
BULAN = ["Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli",
         "Agustus", "September", "Oktober", "November", "Desember"]
GRAFIK = ["Beras Medium", "Telur Ayam Ras", "Cabai Merah Keriting"]
AWAL, AKHIR = "<!-- harga:awal -->", "<!-- harga:akhir -->"
ROOT = Path(__file__).parent


def tanggal_iso(teks):
    hari, bulan, tahun = teks.split()
    return f"{tahun}-{BULAN.index(bulan) + 1:02}-{int(hari):02}"


def olah(respons):
    """Ubah respons API menjadi {tanggal: [(id, komoditas, satuan, harga)]}."""
    if respons.get("status") != "success" or not respons.get("data"):
        raise ValueError(f"Respons API tidak valid: {respons.get('message')}")
    hari_ini = tanggal_iso(respons["request_data"][0]["today"])
    hasil = {hari_ini: []}
    for d in respons["data"]:
        satuan = d["satuan"].split("/")[-1].lower()
        # Harga kemarin ikut disimpan karena bisa direvisi setelah hari berganti.
        kemarin = "-".join(reversed(d["yesterday_date"].split("-")))
        for tanggal, harga in ((hari_ini, d["today"]), (kemarin, d["yesterday"])):
            if harga and int(harga) > 0:
                hasil.setdefault(tanggal, []).append((d["id"], d["name"], satuan, int(harga)))
    if not hasil[hari_ini]:
        raise ValueError("Belum ada harga untuk hari ini")
    return hasil


def rupiah(n):
    return f"Rp{n:,}".replace(",", ".")


def ringkasan(riwayat):
    """riwayat: [(tanggal, {komoditas: (satuan, harga)})], urut dari yang terlama."""
    tanggal, kini = riwayat[-1]
    lalu = riwayat[-2][1] if len(riwayat) > 1 else {}
    baris = [f"Data terakhir: **{tanggal}**", "",
             "| Komoditas | Harga | Perubahan |", "| --- | ---: | ---: |"]
    for nama, (satuan, harga) in kini.items():
        ubah = f"{(harga / lalu[nama][1] - 1) * 100:+.2f}%" if nama in lalu else "-"
        baris.append(f"| {nama} | {rupiah(harga)}/{satuan} | {ubah} |")
    for nama in GRAFIK:
        titik = [(t[5:], isi[nama][1]) for t, isi in riwayat[-30:] if nama in isi]
        if len(titik) > 1:
            baris += ["", "```mermaid", "xychart-beta", f'  title "{nama} (Rp)"',
                      "  x-axis [" + ", ".join(f'"{t}"' for t, _ in titik) + "]",
                      "  line [" + ", ".join(str(h) for _, h in titik) + "]", "```"]
    return "\n".join(baris)


def unduh(percobaan=4, jeda=120):
    minta = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0"})
    for sisa in range(percobaan - 1, -1, -1):
        try:
            with urllib.request.urlopen(minta, timeout=60) as r:
                return json.load(r)
        except OSError as e:  # termasuk URLError dan TimeoutError
            if not sisa:
                raise
            print(f"Gagal ({e}), coba lagi dalam {jeda} detik", flush=True)
            time.sleep(jeda)


def terbaru(hasil):
    """Harga terakhir per id komoditas, dibaca langsung oleh aplikasi lain."""
    tanggal = max(hasil)
    return {"tanggal": tanggal, "harga": {str(b[0]): b[3] for b in hasil[tanggal]}}


def main():
    hasil = olah(unduh())
    folder = ROOT / "data"
    folder.mkdir(exist_ok=True)
    for tanggal, baris in hasil.items():
        with open(folder / f"{tanggal}.csv", "w", encoding="utf-8", newline="") as f:
            tulis = csv.writer(f, lineterminator="\n")
            tulis.writerow(["id", "komoditas", "satuan", "harga"])
            tulis.writerows(baris)
    (ROOT / "terbaru.json").write_text(json.dumps(terbaru(hasil), indent=1) + "\n",
                                       encoding="utf-8", newline="\n")
    riwayat = []
    for berkas in sorted(folder.glob("*.csv"))[-30:]:
        with open(berkas, encoding="utf-8", newline="") as f:
            riwayat.append((berkas.stem, {b["komoditas"]: (b["satuan"], int(b["harga"]))
                                         for b in csv.DictReader(f)}))
    readme = ROOT / "README.md"
    teks = readme.read_text(encoding="utf-8")
    depan, sisa = teks.split(AWAL)
    belakang = sisa.split(AKHIR)[1]
    readme.write_text(f"{depan}{AWAL}\n{ringkasan(riwayat)}\n{AKHIR}{belakang}",
                      encoding="utf-8", newline="\n")
    print(f"Tersimpan: {', '.join(sorted(hasil))}")


if __name__ == "__main__":
    main()
