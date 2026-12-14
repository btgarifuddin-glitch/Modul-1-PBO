import tkinter as tk
from tkinter import messagebox


class KonversiSuhu:

    def __init__(self, root):
        self.root = root
        self.root.title("Konversi Suhu")
        self.root.geometry("400x300")
        self.root.configure(bg="#EAF0F8")

        # Judul
        tk.Label(
            root,
            text="KONVERSI SUHU",
            font=("Arial", 18, "bold"),
            bg="#EAF0F8",
            fg="#142D4E"
        ).pack(pady=20)

        # Label Celsius
        tk.Label(
            root,
            text="Masukkan Suhu Celsius:",
            font=("Arial", 11),
            bg="#EAF0F8"
        ).pack()

        # Input Celsius
        self.entry_celsius = tk.Entry(
            root,
            font=("Arial", 12),
            justify="center"
        )
        self.entry_celsius.pack(pady=10)

        # Tombol konversi
        tk.Button(
            root,
            text="Konversi ke Fahrenheit",
            font=("Arial", 11, "bold"),
            bg="#2563EB",
            fg="white",
            command=self.konversi
        ).pack(pady=10)

        # Label hasil
        self.label_hasil = tk.Label(
            root,
            text="Hasil: -",
            font=("Arial", 14, "bold"),
            bg="#EAF0F8",
            fg="#142D4E"
        )
        self.label_hasil.pack(pady=15)

    def konversi(self):
        try:
            celsius = float(self.entry_celsius.get())

            fahrenheit = (celsius * 9/5) + 32

            self.label_hasil.config(
                text=f"Hasil: {fahrenheit:.2f} °F"
            )

        except ValueError:
            messagebox.showerror(
                "Error",
                "Masukkan angka Celsius yang benar!"
            )


if __name__ == "__main__":
    root = tk.Tk()
    app = KonversiSuhu(root)
    root.mainloop()