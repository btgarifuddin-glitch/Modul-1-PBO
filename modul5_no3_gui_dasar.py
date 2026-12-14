import tkinter as tk
from tkinter import messagebox


class AplikasiGUI:

    def __init__(self, root):
        self.root = root
        self.root.title("Aplikasi GUI Sederhana")
        self.root.geometry("400x300")
        self.root.configure(bg="#EAF0F8")

        # Label
        self.label = tk.Label(
            root,
            text="APLIKASI INPUT NAMA",
            font=("Arial", 16, "bold"),
            bg="#EAF0F8",
            fg="#142D4E"
        )
        self.label.pack(pady=20)

        # Entry
        self.entry = tk.Entry(
            root,
            width=30,
            font=("Arial", 12)
        )
        self.entry.pack(pady=10)

        # Button tampilkan
        self.button = tk.Button(
            root,
            text="Tampilkan Nama",
            width=20,
            bg="#2563EB",
            fg="white",
            command=self.tampilkan_nama
        )
        self.button.pack(pady=10)

        # Button hapus
        self.button_hapus = tk.Button(
            root,
            text="Hapus",
            width=20,
            command=self.hapus_nama
        )
        self.button_hapus.pack(pady=5)

    def tampilkan_nama(self):
        nama = self.entry.get()

        if nama:
            messagebox.showinfo(
                "Hasil",
                f"Halo, {nama}!"
            )
        else:
            messagebox.showwarning(
                "Peringatan",
                "Masukkan nama terlebih dahulu!"
            )

    def hapus_nama(self):
        self.entry.delete(0, tk.END)


if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiGUI(root)
    root.mainloop()