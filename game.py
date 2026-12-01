"""Class utama: mengatur halaman, queue berita, dan stack riwayat."""
from collections import deque

from data_berita import BERITA
from halaman import HalamanAwal, HalamanBerita, HalamanLevel
from model import Berita, Pemain


class Game:
    def __init__(self, root):
        self.root = root
        self.root.title("detektif berita")
        self.root.geometry("1000x700")
        self.root.resizable(False, False)

        self.pemain = Pemain(len(BERITA))
        self.antrean = deque()  # queue berita (masuk duluan, keluar duluan)
        self.riwayat = []       # stack riwayat (masuk terakhir, tampil duluan)
        self.level = 1
        self.halaman = None
        self.tampilkan(HalamanAwal)

    def tampilkan(self, kelas_halaman):
        if self.halaman:
            self.halaman.destroy()
        self.halaman = kelas_halaman(self)
        self.halaman.pack(fill="both", expand=True)

    def mulai_level(self, level):
        self.level = level
        self.pemain.set_skor(level, 0)
        self.antrean = deque(Berita(*data) for data in BERITA[level])
        self.tampilkan(HalamanBerita)

    def hapus_riwayat_terakhir(self):
        if self.riwayat:
            self.riwayat.pop()  # stack: buang yang paling baru
            self.tampilkan(HalamanLevel)  # muat ulang halaman

    def teks_riwayat(self):
        if not self.riwayat:
            return "belum ada riwayat jawaban"
        salinan = self.riwayat.copy()
        baris = ["Riwayat terbaru:"]
        while salinan and len(baris) <= 3:
            judul, benar = salinan.pop()  # stack: pop
            baris.append(f"{'BENAR' if benar else 'SALAH'} - {judul}")
        return "\n".join(baris)