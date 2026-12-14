import tkinter as tk
from tkinter import ttk, messagebox


# Class Tugas
class Tugas:

    def __init__(self, nama, deskripsi):
        self.nama = nama
        self.deskripsi = deskripsi
        self.status = "Belum Selesai"


# Class Aplikasi
class AplikasiTodo:

    def __init__(self, root):
        self.root = root
        self.root.title("Aplikasi To-Do List")
        self.root.geometry("700x500")
        self.root.configure(bg="#EAF0F8")

        # List untuk menyimpan objek tugas
        self.daftar_tugas = []

        # Judul
        tk.Label(
            root,
            text="MANAJEMEN TUGAS",
            font=("Arial", 20, "bold"),
            bg="#EAF0F8",
            fg="#142D4E"
        ).pack(pady=15)

        # Frame input
        frame_input = tk.Frame(root, bg="#EAF0F8")
        frame_input.pack(pady=10)

        tk.Label(
            frame_input,
            text="Nama Tugas:",
            bg="#EAF0F8"
        ).grid(row=0, column=0, padx=5, pady=5)

        self.entry_nama = tk.Entry(
            frame_input,
            width=30
        )
        self.entry_nama.grid(row=0, column=1, padx=5)

        tk.Label(
            frame_input,
            text="Deskripsi:",
            bg="#EAF0F8"
        ).grid(row=1, column=0, padx=5, pady=5)

        self.entry_deskripsi = tk.Entry(
            frame_input,
            width=30
        )
        self.entry_deskripsi.grid(row=1, column=1, padx=5)

        # Tombol
        frame_tombol = tk.Frame(root, bg="#EAF0F8")
        frame_tombol.pack(pady=10)

        tk.Button(
            frame_tombol,
            text="Tambah",
            width=12,
            command=self.tambah_tugas
        ).grid(row=0, column=0, padx=5)

        tk.Button(
            frame_tombol,
            text="Edit",
            width=12,
            command=self.edit_tugas
        ).grid(row=0, column=1, padx=5)

        tk.Button(
            frame_tombol,
            text="Hapus",
            width=12,
            command=self.hapus_tugas
        ).grid(row=0, column=2, padx=5)

        tk.Button(
            frame_tombol,
            text="Tandai Selesai",
            width=15,
            command=self.selesaikan_tugas
        ).grid(row=0, column=3, padx=5)

        # Tabel tugas
        frame_tabel = tk.Frame(root)
        frame_tabel.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)

        self.tree = ttk.Treeview(
            frame_tabel,
            columns=("Nama", "Deskripsi", "Status"),
            show="headings"
        )

        self.tree.heading("Nama", text="Nama Tugas")
        self.tree.heading("Deskripsi", text="Deskripsi")
        self.tree.heading("Status", text="Status")

        self.tree.column("Nama", width=150)
        self.tree.column("Deskripsi", width=250)
        self.tree.column("Status", width=150)

        self.tree.pack(fill=tk.BOTH, expand=True)

    # Menampilkan data ke tabel
    def tampilkan_tugas(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

        for tugas in self.daftar_tugas:
            self.tree.insert(
                "",
                tk.END,
                values=(
                    tugas.nama,
                    tugas.deskripsi,
                    tugas.status
                )
            )

    # Tambah tugas
    def tambah_tugas(self):
        nama = self.entry_nama.get()
        deskripsi = self.entry_deskripsi.get()

        if nama and deskripsi:
            tugas = Tugas(nama, deskripsi)
            self.daftar_tugas.append(tugas)

            self.tampilkan_tugas()

            self.entry_nama.delete(0, tk.END)
            self.entry_deskripsi.delete(0, tk.END)

            messagebox.showinfo(
                "Sukses",
                "Tugas berhasil ditambahkan!"
            )
        else:
            messagebox.showwarning(
                "Peringatan",
                "Isi semua data terlebih dahulu!"
            )

    # Menghapus tugas
    def hapus_tugas(self):
        pilihan = self.tree.selection()

        if pilihan:
            index = self.tree.index(pilihan[0])
            del self.daftar_tugas[index]

            self.tampilkan_tugas()

            messagebox.showinfo(
                "Sukses",
                "Tugas berhasil dihapus!"
            )
        else:
            messagebox.showwarning(
                "Peringatan",
                "Pilih tugas yang ingin dihapus!"
            )

    # Edit tugas
    def edit_tugas(self):
        pilihan = self.tree.selection()

        if pilihan:
            index = self.tree.index(pilihan[0])

            nama = self.entry_nama.get()
            deskripsi = self.entry_deskripsi.get()

            if nama and deskripsi:
                self.daftar_tugas[index].nama = nama
                self.daftar_tugas[index].deskripsi = deskripsi

                self.tampilkan_tugas()

                self.entry_nama.delete(0, tk.END)
                self.entry_deskripsi.delete(0, tk.END)

                messagebox.showinfo(
                    "Sukses",
                    "Tugas berhasil diedit!"
                )
            else:
                messagebox.showwarning(
                    "Peringatan",
                    "Masukkan nama dan deskripsi baru!"
                )
        else:
            messagebox.showwarning(
                "Peringatan",
                "Pilih tugas yang ingin diedit!"
            )

    # Tandai tugas selesai
    def selesaikan_tugas(self):
        pilihan = self.tree.selection()

        if pilihan:
            index = self.tree.index(pilihan[0])

            self.daftar_tugas[index].status = "Selesai"

            self.tampilkan_tugas()

            messagebox.showinfo(
                "Sukses",
                "Tugas berhasil ditandai selesai!"
            )
        else:
            messagebox.showwarning(
                "Peringatan",
                "Pilih tugas terlebih dahulu!"
            )


if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiTodo(root)
    root.mainloop()