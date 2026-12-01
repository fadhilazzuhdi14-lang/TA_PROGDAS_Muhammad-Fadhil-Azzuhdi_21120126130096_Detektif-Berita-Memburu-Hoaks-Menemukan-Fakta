"""Function dan tombol untuk membuat tampilan."""
import tkinter as tk

from tema import COKLAT_MUDA, COKLAT_SEDANG, COKELAT, PUTIH


def buat_label(induk, teks, ukuran=16, jarak=10, warna="black"):
    label = tk.Label(induk, text=teks, font=("Arial", ukuran), fg=warna,
                     wraplength=850, justify="center")
    label.pack(pady=jarak)
    return label


class TombolBulat(tk.Canvas):
    """Tombol bersudut bulat. Mewarisi tk.Canvas (inheritance)."""

    def __init__(self, induk, teks, perintah, lebar=180, tinggi=48):
        super().__init__(induk, width=lebar, height=tinggi, bg=induk.cget("bg"),
                         highlightthickness=0, cursor="hand2")
        self.teks = teks
        self.perintah = perintah
        self.aktif = True
        self.bind("<Configure>", lambda event: self.gambar(event.width, event.height))
        self.bind("<Button-1>", lambda event: self.klik())
        self.bind("<Enter>", lambda event: self.warnai(COKELAT))
        self.bind("<Leave>", lambda event: self.warnai(COKLAT_SEDANG))

    def gambar(self, lebar, tinggi):
        self.delete("all")
        r = 16  # besar lengkungan sudut
        x, y = lebar - 1, tinggi - 1
        titik = [r, 0, r, 0, x - r, 0, x - r, 0, x, 0, x, r, x, r, x, y - r, x, y - r,
                 x, y, x - r, y, x - r, y, r, y, r, y, 0, y, 0, y - r, 0, y - r,
                 0, r, 0, r, 0, 0]
        self.create_polygon(titik, smooth=True, tags="latar",
                            fill=COKLAT_SEDANG if self.aktif else "#cfc6bb")
        self.create_text(lebar / 2, tinggi / 2, text=self.teks, fill=PUTIH,
                         font=("Arial", 14, "bold"))

    def warnai(self, warna):
        if self.aktif:
            self.itemconfig("latar", fill=warna)

    def klik(self):
        if self.aktif:
            self.perintah()

    def nonaktifkan(self):
        self.aktif = False
        self.itemconfig("latar", fill="#cfc6bb")
        super().config(cursor="arrow")


def buat_tombol(induk, teks, perintah, lebar=10):
    return TombolBulat(induk, teks, perintah, lebar * 14 + 40)


def buat_kartu(induk):
    return tk.Frame(induk, bg=PUTIH, highlightthickness=2,
                    highlightbackground=COKLAT_SEDANG)


def teks_kartu(induk, teks, font, warna, jarak):
    tk.Label(induk, text=teks, font=font, fg=warna, bg=PUTIH,
             wraplength=820).pack(pady=jarak)


def teks_latar(induk, teks, font, jarak):
    tk.Label(induk, text=teks, font=font, fg=COKELAT, bg=COKLAT_MUDA).pack(pady=jarak)


def tombol_coklat(induk, teks, perintah):
    return TombolBulat(induk, teks, perintah)
