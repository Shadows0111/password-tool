import unittest

from parola_araci import (
    analiz_et,
    ardisik_var_mi,
    entropi_hesapla,
    parola_uret,
    tekrar_var_mi,
)


class ParolaAraciTestleri(unittest.TestCase):
    def test_yaygin_parola_cok_zayif(self):
        self.assertLess(analiz_et("123456")["puan"], 30)

    def test_guclu_parola_yuksek_puan(self):
        self.assertGreaterEqual(analiz_et("kT9#vLq2@xZp7!mW")["puan"], 70)

    def test_ardisik_ve_tekrar(self):
        self.assertTrue(ardisik_var_mi("abc"))
        self.assertTrue(ardisik_var_mi("xx321yy"))
        self.assertFalse(ardisik_var_mi("a1c9"))
        self.assertTrue(tekrar_var_mi("baaab"))
        self.assertFalse(tekrar_var_mi("abab"))

    def test_entropi_uzunlukla_artar(self):
        self.assertGreater(entropi_hesapla("abcdefghij"), entropi_hesapla("abcde"))

    def test_uretilen_parola_uzunlugu(self):
        self.assertEqual(len(parola_uret(20)), 20)

    def test_uretilen_parola_tum_turleri_icerir(self):
        for _ in range(50):
            p = parola_uret(12)
            self.assertTrue(any(c.islower() for c in p))
            self.assertTrue(any(c.isupper() for c in p))
            self.assertTrue(any(c.isdigit() for c in p))
            self.assertTrue(any(not c.isalnum() for c in p))

    def test_cok_kisa_uzunluk_hata_verir(self):
        with self.assertRaises(ValueError):
            parola_uret(2)


if __name__ == "__main__":
    unittest.main()
