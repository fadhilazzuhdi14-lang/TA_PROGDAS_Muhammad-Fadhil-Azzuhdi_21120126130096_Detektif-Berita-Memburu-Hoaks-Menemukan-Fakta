"""Semua halaman game (inheritance dari class Halaman)."""
import tkinter as tk

from data_berita import BERITA
from komponen import (buat_label, buat_tombol, buat_kartu, teks_kartu, teks_latar, tombol_coklat, TombolBulat)
from tema import BIRU, MERAH, COKLAT_MUDA, COKLAT_SEDANG, KRIM, COKELAT, ABU, PUTIH


class Halaman(tk.Frame):
    """Class induk untuk semua halaman."""

    def __init__(self, game):
        super().__init__(game.root)
        self.game = game
        self.susun()

    def susun(self):
        raise NotImplementedError("susun() harus dibuat di class anak")


class HalamanAwal(Halaman):
    """Halaman login."""

    def susun(self):
        self.config(bg=COKLAT_MUDA)
        kartu = buat_kartu(self)
        kartu.place(relx=0.5, rely=0.5, anchor="center", width=440, height=500)

        teks_kartu(kartu, "DETEKTIF BERITA", ("Arial", 26, "bold"), COKELAT, (45, 5))
        teks_kartu(kartu, "Bongkar hoaks, temukan fakta!", ("Arial", 13), ABU, (0, 35))

        tk.Label(kartu, text="Nama pemain", font=("Arial", 12, "bold"),
                 bg=PUTIH, fg=COKELAT).pack(anchor="w", padx=50)
        self.entry = tk.Entry(kartu, font=("Arial", 16), bg=KRIM, fg=COKELAT,
                              relief="flat", highlightthickness=2,
                              highlightbackground=COKLAT_SEDANG, highlightcolor=COKELAT)
        self.entry.pack(fill="x", padx=50, pady=(8, 5), ipady=10)
        self.entry.bind("<Return>", lambda event: self.mulai())  # tombol Enter
        self.entry.focus_set()

        self.pesan = tk.Label(kartu, text="", font=("Arial", 11), bg=PUTIH, fg=MERAH)
        self.pesan.pack()
        tombol_coklat(kartu, "MASUK", self.mulai).pack(fill="x", padx=50, pady=(15, 0))
        teks_kartu(kartu, "Masukkan nama untuk mulai bermain", ("Arial", 10), ABU, (25, 0))

    def mulai(self):
        nama = self.entry.get().strip()
        if not nama:  # nama kosong: tidak bisa lanjut
            self.pesan.config(text="Nama wajib diisi!")
            self.entry.focus_set()
            return
        self.game.pemain.nama = nama  # memakai setter
        self.game.tampilkan(HalamanLevel)


class HalamanLevel(Halaman):
    """Halaman pemilihan level berbentuk kartu."""

    def susun(self):
        self.config(bg=COKLAT_MUDA)
        pemain = self.game.pemain
        teks_latar(self, f"Selamat datang, {pemain.nama}!", ("Arial", 24, "bold"), (35, 5))
        teks_latar(self, f"Pilih level  |  Total skor: {pemain.total_skor()}",
                   ("Arial", 14), (0, 25))

        baris = tk.Frame(self, bg=COKLAT_MUDA)
        baris.pack()
        keterangan = ["Mudah", "Sedang", "Sulit"]  # array tingkat kesulitan
        for level, tingkat in zip(BERITA, keterangan):  # pengulangan membuat kartu
            kartu = buat_kartu(baris)
            kartu.config(width=260, height=270)
            kartu.pack(side="left", padx=18)
            kartu.pack_propagate(False)
            teks_kartu(kartu, f"LEVEL {level}", ("Arial", 22, "bold"), COKELAT, (30, 5))
            teks_kartu(kartu, tingkat, ("Arial", 14), ABU, (0, 20))
            teks_kartu(kartu, f"Skor: {pemain.get_skor(level)}/{len(BERITA[level])}",
                       ("Arial", 14, "bold"), COKELAT, (0, 25))
            tombol_coklat(kartu, "MAIN", lambda l=level: self.game.mulai_level(l)).pack(
                fill="x", padx=35)

        riwayat = buat_kartu(self)
        riwayat.pack(fill="x", padx=60, pady=(20, 0))
        teks_kartu(riwayat, self.game.teks_riwayat(), ("Arial", 12), COKELAT, (10, 5))
        TombolBulat(riwayat, "hapus riwayat terakhir",
                    self.game.hapus_riwayat_terakhir, 260).pack(pady=(0, 10))


class HalamanBerita(Halaman):
    """Tata letak ala siaran berita TV: header, isi rata kiri, teks berjalan."""

    def susun(self):
        game = self.game
        self.berita = game.antrean.popleft()  # queue: ambil berita terdepan
        total = len(BERITA[game.level])
        nomor = total - len(game.antrean)
        self.id_jalan = None
        self.config(bg="white")

        self.susun_header(nomor, total)
        self.susun_teks_berjalan()  # dipasang dulu agar selalu di bawah
        self.susun_isi()

    def susun_header(self, nomor, total):
        header = tk.Frame(self, bg=BIRU, height=70)
        header.pack(fill="x")
        header.pack_propagate(False)
        tk.Label(header, text="DETEKTIF TV", font=("Arial", 22, "bold"),
                 bg=BIRU, fg="white").pack(side="left", padx=30)
        self.label_skor = tk.Label(header, text=self.teks_skor(), font=("Arial", 14, "bold"),
                                   bg=BIRU, fg="white")
        self.label_skor.pack(side="right", padx=30)
        tk.Label(header, text=f"LEVEL {self.game.level}  |  BERITA {nomor}/{total}",
                 font=("Arial", 14), bg=BIRU, fg="white").pack(side="right")
        tk.Frame(self, bg=MERAH, height=6).pack(fill="x")

    def susun_isi(self):
        self.isi = tk.Frame(self, bg="white")
        self.isi.pack(fill="both", expand=True, padx=60, pady=(25, 0))

        tk.Label(self.isi, text=" CEK FAKTA ", font=("Arial", 12, "bold"),
                 bg=MERAH, fg="white", pady=4).pack(anchor="w")
        self.teks_kiri(self.isi, self.berita.judul, ("Arial", 22, "bold"), BIRU, (12, 12))
        tk.Frame(self.isi, bg="#cccccc", height=2).pack(fill="x")
        self.teks_kiri(self.isi, self.berita.isi, ("Arial", 16), "#222222", (12, 20))
        self.teks_kiri(self.isi, "Menurutmu, berita ini FAKTA atau HOAKS?",
                       ("Arial", 13, "italic"), "#555555", (0, 8))

        baris = tk.Frame(self.isi, bg="white")
        baris.pack(anchor="w")
        self.tombol_jawab = []  # array (list) tombol jawaban
        for pilihan in ("FAKTA", "HOAKS"):
            tombol = tk.Button(baris, text=pilihan, command=lambda p=pilihan: self.jawab(p),
                               font=("Arial", 16), width=10, pady=4)
            tombol.pack(side="left", padx=(0, 20))
            self.tombol_jawab.append(tombol)

    def teks_kiri(self, induk, teks, font, warna, jarak):
        tk.Label(induk, text=teks, font=font, fg=warna, bg="white", wraplength=880,
                 justify="left", anchor="w").pack(fill="x", pady=jarak)

    def teks_skor(self):
        return f"SKOR {self.game.pemain.get_skor(self.game.level)}"

    def susun_teks_berjalan(self):
        bar = tk.Frame(self, bg=BIRU, height=42)
        bar.pack(side="bottom", fill="x")
        bar.pack_propagate(False)
        tk.Label(bar, text=" INFO ", font=("Arial", 14, "bold"),
                 bg=MERAH, fg="white").pack(side="left", fill="y")
        self.teks_jalan = ("Cek sumbernya  •  Baca sampai selesai  •  "
                           "Jangan asal sebarkan  •  Periksa tanggal dan foto  •  ")
        self.label_jalan = tk.Label(bar, font=("Courier", 14), bg=BIRU, fg="white",
                                    anchor="w")
        self.label_jalan.pack(side="left", fill="both", expand=True, padx=10)
        self.jalankan_teks()

    def jalankan_teks(self):
        self.label_jalan.config(text=self.teks_jalan * 2)
        self.teks_jalan = self.teks_jalan[1:] + self.teks_jalan[0]
        self.id_jalan = self.after(150, self.jalankan_teks)  # pengulangan berkala

    def destroy(self):
        if self.id_jalan:
            self.after_cancel(self.id_jalan)
        super().destroy()

    def jawab(self, pilihan):
        for tombol in self.tombol_jawab:
            tombol.config(state="disabled")

        game = self.game
        benar = self.berita.cek(pilihan)
        if benar:
            game.pemain.tambah_skor(game.level)
            self.label_skor.config(text=self.teks_skor())
        game.riwayat.append((self.berita.judul, benar))  # stack: push

        warna = "#1b7f3b" if benar else MERAH
        pesan = "BENAR!" if benar else f"SALAH! Jawabannya {self.berita.jawaban}."
        kotak = tk.Frame(self.isi, bg="#f1f1f1")
        kotak.pack(fill="x", pady=(18, 0))
        tk.Frame(kotak, bg=warna, width=8).pack(side="left", fill="y")

        tujuan = HalamanBerita if game.antrean else HalamanSkor
        tk.Button(kotak, text="lanjut", command=lambda: game.tampilkan(tujuan),
                  font=("Arial", 16), width=6, pady=4).pack(
            side="right", padx=15, pady=10)
        tk.Label(kotak, text=f"{pesan}\n{self.berita.penjelasan}", font=("Arial", 14),
                 fg=warna, bg="#f1f1f1", wraplength=660, justify="left",
                 anchor="w").pack(side="left", fill="x", padx=15, pady=12)


class HalamanSkor(Halaman):
    def susun(self):
        game = self.game
        buat_label(self, f"Level {game.level} selesai!", 24, 80)
        buat_label(self, f"{game.pemain.nama}, skormu "
                         f"{game.pemain.get_skor(game.level)} dari {len(BERITA[game.level])}",
                   20, 30)
        buat_tombol(self, "pilih level", lambda: game.tampilkan(HalamanLevel)).pack(pady=40)