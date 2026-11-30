import tkinter as tk
from PIL import Image, ImageTk
from Software import BeritaSoftware

root = tk.Tk()
root.title("Detektif Berita!! Memburu Hoaks, Menemukan Fakta.")
root.geometry("1000x600")
root.resizable(False, False)

CoolWallpaper_image = Image.open("image/wallpaper/CoolWallpaper.png")
CoolWallpaper_image = CoolWallpaper_image.resize((1000, 600))
CoolWallpaper = ImageTk.PhotoImage(CoolWallpaper_image)
CoolWallpaper_label = tk.Label(root, image=CoolWallpaper)
CoolWallpaper_label.place(x=0, y=0, relwidth=1, relheight=1)

def BukaBerita():
    BeritaSoftware(root)

GambarBerita_asli = Image.open("image/software/berita.png")
GambarBerita_after = GambarBerita_asli.resize((50,50))
GambarBerita_software = ImageTk.PhotoImage(GambarBerita_after)
Berita_software = tk.Button(
    root,
    image=GambarBerita_software,
    bd=1,
    highlightthickness=0,
    relief="flat",
    command=BukaBerita
)
Berita_software.place(x=30, y=15)

berita_label = tk.Label(
    root,
    text="berita",
    bg="#515151",
    fg="#FFFFFF",
    font=("Arial", 10),
)
berita_label.place(x=37, y=68)

root.mainloop()