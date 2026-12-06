"""
Parola Aracı (Password Toolkit)

Komut satırından çalışan, iki işi olan küçük bir güvenlik aracı:
  1. kontrol : Bir parolanın gücünü analiz eder ve öneriler verir.
  2. uret    : Kriptografik olarak güvenli rastgele parola üretir.

Sadece Python standart kütüphanesini kullanır (kurulum gerekmez).
"""

import argparse
import getpass
import math
import random
import string
import sys

# Çok yaygın kullanılan zayıf parolalardan küçük bir örnek liste.
# Gerçek hayatta bu liste milyonlarca kayıt içerebilir (örn. rockyou.txt).
YAYGIN_PAROLALAR = {
    "123456", "12345678", "123456789", "password", "qwerty", "abc123",
    "111111", "123123", "admin", "letmein", "welcome", "iloveyou",
    "sifre", "sifre123", "parola", "parola123", "galatasaray", "fenerbahce",
    "besiktas", "trabzonspor", "qwerty123", "1q2w3e4r", "password1",
}

KUCUK = string.ascii_lowercase
BUYUK = string.ascii_uppercase
RAKAM = string.digits
SEMBOL = "!@#$%^&*()-_=+[]{};:,.<>?"


def karakter_havuzu_boyutu(parola):
    """Parolada kullanılan karakter türlerine göre havuz büyüklüğünü döndürür."""
    havuz = 0
    if any(c in KUCUK for c in parola):
        havuz += len(KUCUK)
    if any(c in BUYUK for c in parola):
        havuz += len(BUYUK)
    if any(c in RAKAM for c in parola):
        havuz += len(RAKAM)
    if any(not c.isalnum() for c in parola):
        havuz += len(SEMBOL)
    return havuz


def entropi_hesapla(parola):
    """
    Parolanın tahmini entropisini (bit) hesaplar.
    Formül: uzunluk * log2(karakter havuzu)
    Entropi ne kadar yüksekse tahmin etmek o kadar zordur.
    """
    havuz = karakter_havuzu_boyutu(parola)
    if havuz == 0:
        return 0.0
    return len(parola) * math.log2(havuz)


def ardisik_var_mi(parola, uzunluk=3):
    """'abc', '123', '321' gibi ardışık karakter dizilerini arar."""
    sayac = 1
    yon = 0
    for onceki, simdiki in zip(parola, parola[1:]):
        fark = ord(simdiki) - ord(onceki)
        if fark in (1, -1) and (yon in (0, fark)):
            sayac += 1
            yon = fark
        else:
            sayac = 1
            yon = 0
        if sayac >= uzunluk:
            return True
    return False


def tekrar_var_mi(parola, uzunluk=3):
    """'aaa', '111' gibi aynı karakterin tekrarını arar."""
    sayac = 1
    for onceki, simdiki in zip(parola, parola[1:]):
        sayac = sayac + 1 if onceki == simdiki else 1
        if sayac >= uzunluk:
            return True
    return False


def analiz_et(parola):
    """
    Parolayı analiz eder ve bir sözlük döndürür:
    puan (0-100), seviye, entropi ve öneriler listesi.
    """
    oneriler = []
    entropi = entropi_hesapla(parola)

    # Entropiyi 0-100 puana çevir (80 bit ve üstü "mükemmel" kabul edildi)
    puan = min(entropi / 80 * 100, 100)

    if len(parola) < 8:
        oneriler.append("En az 8 karakter kullan (ideali 12 ve üstü).")
        puan = min(puan, 20)
    elif len(parola) < 12:
        oneriler.append("12 karakter veya daha uzun bir parola çok daha güvenlidir.")

    if parola.lower() in YAYGIN_PAROLALAR:
        oneriler.append("Bu parola çok yaygın! Saldırganlar ilk bunu dener.")
        puan = min(puan, 5)

    if ardisik_var_mi(parola):
        oneriler.append("Ardışık karakterlerden (abc, 123) kaçın.")
        puan -= 15

    if tekrar_var_mi(parola):
        oneriler.append("Aynı karakteri art arda tekrarlama (aaa, 111).")
        puan -= 15

    if not any(c in KUCUK for c in parola):
        oneriler.append("Küçük harf ekle.")
    if not any(c in BUYUK for c in parola):
        oneriler.append("Büyük harf ekle.")
    if not any(c in RAKAM for c in parola):
        oneriler.append("Rakam ekle.")
    if not any(not c.isalnum() for c in parola):
        oneriler.append("Özel karakter ekle (!, @, # gibi).")

    puan = max(0, min(100, round(puan)))

    if puan < 30:
        seviye = "Çok zayıf"
    elif puan < 50:
        seviye = "Zayıf"
    elif puan < 70:
        seviye = "Orta"
    elif puan < 90:
        seviye = "Güçlü"
    else:
        seviye = "Çok güçlü"

    return {
        "puan": puan,
        "seviye": seviye,
        "entropi": round(entropi, 1),
        "oneriler": oneriler,
    }


def parola_uret(uzunluk=16, buyuk=True, rakam=True, sembol=True):
    """
    Güvenli rastgele parola üretir.
    Normal 'random' yerine 'random.SystemRandom' kullanılır çünkü güvenlik amaçlı
    (tahmin edilemez) rastgelelik sağlar (işletim sisteminin kaynağını kullanır).
    """
    gruplar = [KUCUK]
    if buyuk:
        gruplar.append(BUYUK)
    if rakam:
        gruplar.append(RAKAM)
    if sembol:
        gruplar.append(SEMBOL)

    if uzunluk < len(gruplar):
        raise ValueError(f"Uzunluk en az {len(gruplar)} olmalı.")

    sistem_rastgele = random.SystemRandom()  # işletim sisteminin güvenli kaynağı
    havuz = "".join(gruplar)

    # Her gruptan en az bir karakter garanti edilir
    parola = [sistem_rastgele.choice(grup) for grup in gruplar]
    parola += [sistem_rastgele.choice(havuz) for _ in range(uzunluk - len(parola))]
    sistem_rastgele.shuffle(parola)
    return "".join(parola)


def kontrol_komutu(args):
    # getpass: parola yazılırken ekranda görünmez ve komut geçmişine kaydolmaz
    parola = args.parola or getpass.getpass("Kontrol edilecek parola: ")
    if not parola:
        print("Boş parola girdin.")
        return 1

    sonuc = analiz_et(parola)
    print(f"\nPuan    : {sonuc['puan']}/100")
    print(f"Seviye  : {sonuc['seviye']}")
    print(f"Entropi : {sonuc['entropi']} bit")
    if sonuc["oneriler"]:
        print("\nÖneriler:")
        for oneri in sonuc["oneriler"]:
            print(f"  - {oneri}")
    else:
        print("\nHarika, önerilecek bir şey yok!")
    return 0


def uret_komutu(args):
    try:
        for _ in range(args.adet):
            print(parola_uret(args.uzunluk, not args.buyuk_yok,
                              not args.rakam_yok, not args.sembol_yok))
    except ValueError as hata:
        print(f"Hata: {hata}")
        return 1
    return 0


def main():
    ana = argparse.ArgumentParser(description="Parola analiz ve üretim aracı")
    alt = ana.add_subparsers(dest="komut", required=True)

    kontrol = alt.add_parser("kontrol", help="Parola gücünü analiz et")
    kontrol.add_argument("--parola", help="(Önerilmez) Parolayı doğrudan yaz")
    kontrol.set_defaults(islev=kontrol_komutu)

    uret = alt.add_parser("uret", help="Rastgele parola üret")
    uret.add_argument("--uzunluk", type=int, default=16, help="Varsayılan: 16")
    uret.add_argument("--adet", type=int, default=1, help="Kaç parola üretilsin")
    uret.add_argument("--buyuk-yok", action="store_true", help="Büyük harf kullanma")
    uret.add_argument("--rakam-yok", action="store_true", help="Rakam kullanma")
    uret.add_argument("--sembol-yok", action="store_true", help="Sembol kullanma")
    uret.set_defaults(islev=uret_komutu)

    args = ana.parse_args()
    sys.exit(args.islev(args))


if __name__ == "__main__":
    main()
