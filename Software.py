import tkinter as tk

class HalamanData:
    def __init__(self, parent):
        self.window = tk.Toplevel(parent)
        self.window.title("Halaman Data")
        self.window.geometry("400x300")

        tombol = tk.Button(
            self.window,
            text="Tambah Data",
            command=lambda: FormTambahData(self.window)
        )
        tombol.pack(pady=20)


class FormTambahData:
    def __init__(self, parent):
        self.window = tk.Toplevel(parent)
        self.window.title("Tambah Data")
        self.window.geometry("300x200")

        label = tk.Label(
            self.window,
            text="Form Tambah Data"
        )
        label.pack(pady=20)


class FormEditData:
    def __init__(self, parent):
        self.window = tk.Toplevel(parent)
        self.window.title("Edit Data")
        self.window.geometry("300x200")