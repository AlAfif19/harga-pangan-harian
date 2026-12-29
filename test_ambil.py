import unittest

from ambil import olah, ringkasan


def respons(today=13797):
    return {"status": "success", "request_data": [{"today": "1 Januari 2027"}],
            "data": [{"id": 28, "name": "Beras Medium", "satuan": "Rp./Kg", "today": today,
                      "yesterday": 13816, "yesterday_date": "31-12-2026"}]}


class TestAmbil(unittest.TestCase):
    def test_olah_lintas_tahun(self):
        self.assertEqual(olah(respons()), {
            "2027-01-01": [(28, "Beras Medium", "kg", 13797)],
            "2026-12-31": [(28, "Beras Medium", "kg", 13816)]})

    def test_tolak_data_kosong_atau_gagal(self):
        for buruk in (respons(0), respons(None), {"status": "error"}):
            with self.assertRaises(ValueError):
                olah(buruk)

    def test_ringkasan(self):
        teks = ringkasan([("2026-12-31", {"Beras Medium": ("kg", 10000)}),
                          ("2027-01-01", {"Beras Medium": ("kg", 11000)})])
        self.assertIn("| Beras Medium | Rp11.000/kg | +10.00% |", teks)
        self.assertIn("line [10000, 11000]", teks)


if __name__ == "__main__":
    unittest.main()
