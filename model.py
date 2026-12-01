"""Class data: Berita dan Pemain (getter, setter, method)."""
from array import array


class Berita:
    def __init__(self, judul, isi, jawaban, penjelasan):
        self._judul = judul
        self._isi = isi
        self._jawaban = jawaban
        self._penjelasan = penjelasan

    # getter
    @property
    def judul(self):
        return self._judul

    @property
    def isi(self):
        return self._isi

    @property
    def jawaban(self):
        return self._jawaban

    @property
    def penjelasan(self):
        return self._penjelasan

    # method
    def cek(self, pilihan):
        return pilihan == self._jawaban


class Pemain:
    def __init__(self, jumlah_level):
        self._nama = "Detektif"
        self._skor = array("i", [0] * jumlah_level)  # array skor tiap level

    # getter
    @property
    def nama(self):
        return self._nama

    # setter
    @nama.setter
    def nama(self, nama_baru):
        self._nama = nama_baru.strip()[:20] or "Detektif"

    def get_skor(self, level):
        return self._skor[level - 1]

    def set_skor(self, level, nilai):
        if nilai >= 0:
            self._skor[level - 1] = nilai

    def tambah_skor(self, level):
        self.set_skor(level, self.get_skor(level) + 1)

    def total_skor(self):
        return sum(self._skor)
