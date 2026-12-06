"""
Parola Aracı - Pencereli (GUI) sürüm

parola_araci.py içindeki fonksiyonları kullanır, bu yüzden iki dosya
aynı klasörde olmalı. Sadece Python ile gelen tkinter kütüphanesini kullanır.

Çalıştırmak için:  python parola_araci_gui.py
"""

import tkinter as tk
from tkinter import ttk

from parola_araci import analiz_et, parola_uret

# Seviyeye göre çubuk rengi
RENKLER = {
    "Çok zayıf": "#d9534f",
    "Zayıf": "#e67e22",
    "Orta": "#f0ad4e",
    "Güçlü": "#5cb85c",
    "Çok güçlü": "#2e8b57",
}


class ParolaUygulamasi(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Parola Aracı")
        self.geometry("480x470")
        self.minsize(440, 440)

        # 'clam' teması, ilerleme çubuğunun rengini değiştirmeye izin verir
        stil = ttk.Style(self)
        stil.theme_use("clam")
        stil.configure("Bar.Horizontal.TProgressbar", thickness=18)

        sekmeler = ttk.Notebook(self)
        sekmeler.pack(fill="both", expand=True, padx=10, pady=10)

        self.kontrol_sekmesi = ttk.Frame(sekmeler, padding=15)
        self.uret_sekmesi = ttk.Frame(sekmeler, padding=15)
        sekmeler.add(self.kontrol_sekmesi, text="Parola Kontrol")
        sekmeler.add(self.uret_sekmesi, text="Parola Üret")

        self._kontrol_arayuzu()
        self._uret_arayuzu()

    # ---------------- Kontrol sekmesi ----------------
    def _kontrol_arayuzu(self):
        f = self.kontrol_sekmesi

        ttk.Label(f, text="Parolanı yaz:").pack(anchor="w")

        self.parola_var = tk.StringVar()
        self.parola_var.trace_add("write", lambda *_: self._guncelle())

        self.giris = ttk.Entry(f, textvariable=self.parola_var, show="•",
                               font=("Segoe UI", 12))
        self.giris.pack(fill="x", pady=(4, 6))

        self.goster_var = tk.BooleanVar(value=False)
        ttk.Checkbutton(f, text="Parolayı göster", variable=self.goster_var,
                        command=self._goster_gizle).pack(anchor="w")

        self.cubuk = ttk.Progressbar(f, maximum=100,
                                     style="Bar.Horizontal.TProgressbar")
        self.cubuk.pack(fill="x", pady=(15, 5))

        self.seviye_etiketi = ttk.Label(f, text="Seviye: -",
                                        font=("Segoe UI", 12, "bold"))
        self.seviye_etiketi.pack(anchor="w")

        self.entropi_etiketi = ttk.Label(f, text="Puan: -    Entropi: -")
        self.entropi_etiketi.pack(anchor="w", pady=(0, 10))

        ttk.Label(f, text="Öneriler:").pack(anchor="w")
        self.oneri_kutusu = tk.Text(f, height=8, wrap="word", state="disabled",
                                    font=("Segoe UI", 10), relief="flat",
                                    background="#f4f4f4")
        self.oneri_kutusu.pack(fill="both", expand=True, pady=(4, 0))

    def _goster_gizle(self):
        self.giris.config(show="" if self.goster_var.get() else "•")

    def _oneri_yaz(self, metin):
        self.oneri_kutusu.config(state="normal")
        self.oneri_kutusu.delete("1.0", "end")
        self.oneri_kutusu.insert("1.0", metin)
        self.oneri_kutusu.config(state="disabled")

    def _guncelle(self):
        parola = self.parola_var.get()
        if not parola:
            self.cubuk["value"] = 0
            self.seviye_etiketi.config(text="Seviye: -")
            self.entropi_etiketi.config(text="Puan: -    Entropi: -")
            self._oneri_yaz("")
            return

        sonuc = analiz_et(parola)
        renk = RENKLER[sonuc["seviye"]]
        ttk.Style(self).configure("Bar.Horizontal.TProgressbar",
                                  background=renk)
        self.cubuk["value"] = sonuc["puan"]
        self.seviye_etiketi.config(text=f"Seviye: {sonuc['seviye']}")
        self.entropi_etiketi.config(
            text=f"Puan: {sonuc['puan']}/100    Entropi: {sonuc['entropi']} bit")

        if sonuc["oneriler"]:
            self._oneri_yaz("\n".join("• " + o for o in sonuc["oneriler"]))
        else:
            self._oneri_yaz("Harika, önerilecek bir şey yok!")

    # ---------------- Üret sekmesi ----------------
    def _uret_arayuzu(self):
        f = self.uret_sekmesi

        ttk.Label(f, text="Parola uzunluğu:").pack(anchor="w")

        satir = ttk.Frame(f)
        satir.pack(fill="x", pady=(4, 10))

        self.uzunluk_var = tk.IntVar(value=16)
        self.uzunluk_etiketi = ttk.Label(satir, text="16", width=3)
        ttk.Scale(satir, from_=6, to=40, orient="horizontal",
                  variable=self.uzunluk_var,
                  command=self._uzunluk_degisti).pack(side="left", fill="x",
                                                      expand=True)
        self.uzunluk_etiketi.pack(side="left", padx=(8, 0))

        self.buyuk_var = tk.BooleanVar(value=True)
        self.rakam_var = tk.BooleanVar(value=True)
        self.sembol_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(f, text="Büyük harf (A-Z)",
                        variable=self.buyuk_var).pack(anchor="w")
        ttk.Checkbutton(f, text="Rakam (0-9)",
                        variable=self.rakam_var).pack(anchor="w")
        ttk.Checkbutton(f, text="Sembol (!@#$...)",
                        variable=self.sembol_var).pack(anchor="w")

        ttk.Button(f, text="Parola Üret",
                   command=self._uret).pack(fill="x", pady=(15, 10))

        self.sonuc_var = tk.StringVar()
        ttk.Entry(f, textvariable=self.sonuc_var, state="readonly",
                  font=("Consolas", 13), justify="center").pack(fill="x")

        ttk.Button(f, text="Kopyala",
                   command=self._kopyala).pack(fill="x", pady=(8, 0))

        self.durum_etiketi = ttk.Label(f, text="", foreground="#2e8b57")
        self.durum_etiketi.pack(pady=(8, 0))

        self.uret_gucu = ttk.Label(f, text="")
        self.uret_gucu.pack()

    def _uzunluk_degisti(self, deger):
        uzunluk = int(float(deger))
        self.uzunluk_var.set(uzunluk)
        self.uzunluk_etiketi.config(text=str(uzunluk))

    def _uret(self):
        parola = parola_uret(self.uzunluk_var.get(), self.buyuk_var.get(),
                             self.rakam_var.get(), self.sembol_var.get())
        self.sonuc_var.set(parola)
        self.durum_etiketi.config(text="")
        sonuc = analiz_et(parola)
        self.uret_gucu.config(
            text=f"Güç: {sonuc['seviye']} ({sonuc['entropi']} bit)")

    def _kopyala(self):
        parola = self.sonuc_var.get()
        if not parola:
            self.durum_etiketi.config(text="Önce bir parola üret.",
                                      foreground="#d9534f")
            return
        self.clipboard_clear()
        self.clipboard_append(parola)
        self.durum_etiketi.config(text="Panoya kopyalandı!",
                                  foreground="#2e8b57")


if __name__ == "__main__":
    ParolaUygulamasi().mainloop()
