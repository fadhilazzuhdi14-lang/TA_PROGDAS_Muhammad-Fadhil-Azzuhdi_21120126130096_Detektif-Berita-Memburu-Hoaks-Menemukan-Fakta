import tkinter as tk
from PIL import Image, ImageTk

class BeritaSoftware:
    def __init__(self, parent):
        self.window = tk.Toplevel(parent)
        self.window.title("Berita")
        self.window.geometry("700x500")
        self.window.resizable(False, False)

        self.bgberita_image = Image.open("image/software/bgberita.png")
        self.bgberita_image = self.bgberita_image.resize((700, 500))
        self.bgberita = ImageTk.PhotoImage(self.bgberita_image)
        bgberita_label = tk.Label(self.window, image=self.bgberita)
        bgberita_label.image = self.bgberita
        bgberita_label.place(x=0, y=0, relwidth=1, relheight=1)

        def BeritaLevel1():
            tombol1.place_forget()
            level1_label.place_forget()
            bgberita_label.place_forget()
            self.templatelevel_image = Image.open("image/software/templatelevel.png")
            self.templatelevel_image = self.templatelevel_image.resize((700, 500))
            self.templatelevel = ImageTk.PhotoImage(self.templatelevel_image)
            templatelevel_label = tk.Label(self.window, image=self.templatelevel)
            templatelevel_label.image = self.templatelevel
            templatelevel_label.place(x=0, y=0, relwidth=1, relheight=1)

        self.GambarMataAngin_asli = Image.open("image/software/MataAngin.png")
        self.GambarMataAngin_after = self.GambarMataAngin_asli.resize((50,50))
        self.GambarMataAngin_software = ImageTk.PhotoImage(self.GambarMataAngin_after)
        tombol1 = tk.Button(
            self.window,
            image=self.GambarMataAngin_software,
            relief="flat",
            command=lambda: BeritaLevel1()
        )
        tombol1.image = self.GambarMataAngin_software
        tombol1.place(x=200, y=300)

        level1_label = tk.Label(
            self.window,
            text="level 1",
            bg="#EDEDED",
            fg="#000000",
            font=("Arial", 10),
        )
        level1_label.place(x=206, y=353)