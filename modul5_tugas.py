
import tkinter as tk
from tkinter import ttk, messagebox, filedialog


# ==================================================
# 1. CLASS MAHASISWA
# ==================================================

class Mahasiswa:

    def __init__(self, nim, nama, jurusan, ipk):
        self.nim = nim
        self.nama = nama
        self.jurusan = jurusan
        self.ipk = ipk

    def info(self):
        return (
            f"{self.nim} | {self.nama} | "
            f"{self.jurusan} | {self.ipk:.2f}"
        )

    def update_ipk(self, ipk_baru):
        self.ipk = ipk_baru


# ==================================================
# 2. COLLECTIONS - DICTIONARY OF OBJECTS
# ==================================================

class AplikasiMahasiswa:

    def __init__(self, root):
        self.root = root
        self.root.title("Sistem Manajemen Mahasiswa")
        self.root.geometry("950x650")
        self.root.configure(bg="#EAF0F8")
        self.root.resizable(True, True)

        # Dictionary untuk menyimpan objek mahasiswa
        self.daftar_mahasiswa = {}

        # Data awal mahasiswa
        data_awal = [
            Mahasiswa("23001", "Andi Saputra",
                      "Teknik Informatika", 3.75),
            Mahasiswa("23002", "Budi Santoso",
                      "Sistem Informasi", 3.50),
            Mahasiswa("23003", "Citra Lestari",
                      "Teknik Informatika", 3.90),
            Mahasiswa("23004", "Dina Amelia",
                      "Manajemen", 3.60)
        ]

        for mahasiswa in data_awal:
            self.daftar_mahasiswa[mahasiswa.nim] = mahasiswa

        self.buat_gui()
        self.tampilkan_semua()

    # ==================================================
    # 3. GUI REQUIREMENTS - FRAME INPUT
    # ==================================================

    def buat_gui(self):

        # Judul aplikasi
        tk.Label(
            self.root,
            text="SISTEM MANAJEMEN MAHASISWA",
            font=("Arial", 21, "bold"),
            bg="#EAF0F8",
            fg="#142D4E"
        ).pack(pady=15)

        tk.Label(
            self.root,
            text="Aplikasi Pengelolaan Data Mahasiswa",
            font=("Arial", 11),
            bg="#EAF0F8",
            fg="#475569"
        ).pack()

        # Frame input
        frame_input = tk.LabelFrame(
            self.root,
            text="Input Data Mahasiswa",
            font=("Arial", 11, "bold"),
            bg="#EAF0F8",
            fg="#142D4E",
            padx=15,
            pady=10
        )
        frame_input.pack(fill="x", padx=20, pady=12)

        # NIM
        tk.Label(
            frame_input,
            text="NIM:",
            bg="#EAF0F8"
        ).grid(row=0, column=0, padx=10, pady=8, sticky="w")

        self.entry_nim = tk.Entry(
            frame_input,
            width=30,
            font=("Arial", 10)
        )
        self.entry_nim.grid(row=0, column=1, padx=10, pady=8)

        # Nama
        tk.Label(
            frame_input,
            text="Nama:",
            bg="#EAF0F8"
        ).grid(row=0, column=2, padx=10, pady=8, sticky="w")

        self.entry_nama = tk.Entry(
            frame_input,
            width=30,
            font=("Arial", 10)
        )
        self.entry_nama.grid(row=0, column=3, padx=10, pady=8)

        # Jurusan
        tk.Label(
            frame_input,
            text="Jurusan:",
            bg="#EAF0F8"
        ).grid(row=1, column=0, padx=10, pady=8, sticky="w")

        self.combo_jurusan = ttk.Combobox(
            frame_input,
            width=27,
            values=[
                "Teknik Informatika",
                "Sistem Informasi",
                "Manajemen",
                "Akuntansi"
            ],
            state="readonly"
        )
        self.combo_jurusan.grid(row=1, column=1, padx=10, pady=8)

        # IPK
        tk.Label(
            frame_input,
            text="IPK:",
            bg="#EAF0F8"
        ).grid(row=1, column=2, padx=10, pady=8, sticky="w")

        self.entry_ipk = tk.Entry(
            frame_input,
            width=30,
            font=("Arial", 10)
        )
        self.entry_ipk.grid(row=1, column=3, padx=10, pady=8)

        # ==================================================
        # 3b. TOMBOL OPERASI CRUD
        # ==================================================

        frame_tombol = tk.Frame(
            self.root,
            bg="#EAF0F8"
        )
        frame_tombol.pack(pady=8)

        tk.Button(
            frame_tombol,
            text="Tambah",
            width=13,
            bg="#2563EB",
            fg="white",
            command=self.tambah_mahasiswa
        ).grid(row=0, column=0, padx=5)

        tk.Button(
            frame_tombol,
            text="Update",
            width=13,
            bg="#D97706",
            fg="white",
            command=self.update_mahasiswa
        ).grid(row=0, column=1, padx=5)

        tk.Button(
            frame_tombol,
            text="Hapus",
            width=13,
            bg="#DC2626",
            fg="white",
            command=self.hapus_mahasiswa
        ).grid(row=0, column=2, padx=5)

        tk.Button(
            frame_tombol,
            text="Tampilkan Semua",
            width=16,
            bg="#16A34A",
            fg="white",
            command=self.tampilkan_semua
        ).grid(row=0, column=3, padx=5)

        tk.Button(
            frame_tombol,
            text="Bersihkan",
            width=13,
            command=self.bersihkan_input
        ).grid(row=0, column=4, padx=5)

        # ==================================================
        # 3c. TREEVIEW UNTUK MENAMPILKAN DATA
        # ==================================================

        frame_tabel = tk.LabelFrame(
            self.root,
            text="Daftar Mahasiswa",
            font=("Arial", 11, "bold"),
            bg="#EAF0F8",
            padx=10,
            pady=10
        )
        frame_tabel.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        self.tree = ttk.Treeview(
            frame_tabel,
            columns=("NIM", "Nama", "Jurusan", "IPK"),
            show="headings",
            height=9
        )

        self.tree.heading("NIM", text="NIM")
        self.tree.heading("Nama", text="Nama Mahasiswa")
        self.tree.heading("Jurusan", text="Jurusan")
        self.tree.heading("IPK", text="IPK")

        self.tree.column("NIM", width=100, anchor="center")
        self.tree.column("Nama", width=200)
        self.tree.column("Jurusan", width=250)
        self.tree.column("IPK", width=100, anchor="center")

        self.tree.pack(fill="both", expand=True)

        self.tree.bind(
            "<<TreeviewSelect>>",
            self.pilih_mahasiswa
        )

        # ==================================================
        # 3d. PENCARIAN BERDASARKAN NIM ATAU NAMA
        # ==================================================

        frame_cari = tk.LabelFrame(
            self.root,
            text="Pencarian Mahasiswa",
            bg="#EAF0F8",
            padx=10,
            pady=8
        )
        frame_cari.pack(fill="x", padx=20, pady=5)

        tk.Label(
            frame_cari,
            text="Cari NIM / Nama:",
            bg="#EAF0F8"
        ).pack(side="left", padx=5)

        self.entry_cari = tk.Entry(
            frame_cari,
            width=30
        )
        self.entry_cari.pack(side="left", padx=5)

        tk.Button(
            frame_cari,
            text="Cari",
            command=self.cari_mahasiswa
        ).pack(side="left", padx=5)

        # ==================================================
        # 3e. FILTER BERDASARKAN JURUSAN
        # ==================================================

        tk.Label(
            frame_cari,
            text="Filter Jurusan:",
            bg="#EAF0F8"
        ).pack(side="left", padx=5)

        self.filter_jurusan = ttk.Combobox(
            frame_cari,
            width=22,
            values=[
                "Semua Jurusan",
                "Teknik Informatika",
                "Sistem Informasi",
                "Manajemen",
                "Akuntansi"
            ],
            state="readonly"
        )
        self.filter_jurusan.set("Semua Jurusan")
        self.filter_jurusan.pack(side="left", padx=5)

        self.filter_jurusan.bind(
            "<<ComboboxSelected>>",
            self.filter_mahasiswa
        )

        # ==================================================
        # 4. FITUR TAMBAHAN
        # ==================================================

        frame_tambahan = tk.Frame(
            self.root,
            bg="#EAF0F8"
        )
        frame_tambahan.pack(pady=10)

        tk.Button(
            frame_tambahan,
            text="Rata-rata IPK",
            command=self.hitung_rata_rata
        ).grid(row=0, column=0, padx=10)

        tk.Button(
            frame_tambahan,
            text="IPK Tertinggi",
            command=self.ipk_tertinggi
        ).grid(row=0, column=1, padx=10)

        tk.Button(
            frame_tambahan,
            text="Export Data TXT",
            command=self.export_data
        ).grid(row=0, column=2, padx=10)

    # ==================================================
    # 5. VALIDASI INPUT
    # ==================================================

    def validasi_input(self):

        nim = self.entry_nim.get().strip()
        nama = self.entry_nama.get().strip()
        jurusan = self.combo_jurusan.get().strip()
        ipk_text = self.entry_ipk.get().strip()

        if not nim or not nama or not jurusan or not ipk_text:
            messagebox.showwarning(
                "Peringatan",
                "Semua data harus diisi!"
            )
            return None

        try:
            ipk = float(ipk_text)

            if ipk < 0 or ipk > 4:
                messagebox.showwarning(
                    "Peringatan",
                    "IPK harus berada antara 0 sampai 4!"
                )
                return None

        except ValueError:
            messagebox.showerror(
                "Error",
                "IPK harus berupa angka!"
            )
            return None

        return nim, nama, jurusan, ipk

    # ==================================================
    # 6. FUNGSI TAMBAH MAHASISWA
    # ==================================================

    def tambah_mahasiswa(self):

        data = self.validasi_input()

        if data is None:
            return

        nim, nama, jurusan, ipk = data

        if nim in self.daftar_mahasiswa:
            messagebox.showwarning(
                "Peringatan",
                "NIM sudah terdaftar!"
            )
            return

        mahasiswa = Mahasiswa(nim, nama, jurusan, ipk)

        self.daftar_mahasiswa[nim] = mahasiswa

        self.tampilkan_semua()
        self.bersihkan_input()

        messagebox.showinfo(
            "Sukses",
            "Data mahasiswa berhasil ditambahkan!"
        )

    # ==================================================
    # 7. FUNGSI HAPUS MAHASISWA
    # ==================================================

    def hapus_mahasiswa(self):

        pilihan = self.tree.selection()

        if not pilihan:
            messagebox.showwarning(
                "Peringatan",
                "Pilih mahasiswa yang ingin dihapus!"
            )
            return

        nim = self.tree.item(pilihan[0], "values")[0]

        konfirmasi = messagebox.askyesno(
            "Konfirmasi",
            f"Yakin ingin menghapus mahasiswa {nim}?"
        )

        if konfirmasi:
            del self.daftar_mahasiswa[nim]

            self.tampilkan_semua()
            self.bersihkan_input()

            messagebox.showinfo(
                "Sukses",
                "Data mahasiswa berhasil dihapus!"
            )

    # ==================================================
    # 8. FUNGSI UPDATE MAHASISWA
    # ==================================================

    def update_mahasiswa(self):

        pilihan = self.tree.selection()

        if not pilihan:
            messagebox.showwarning(
                "Peringatan",
                "Pilih mahasiswa yang ingin diupdate!"
            )
            return

        data = self.validasi_input()

        if data is None:
            return

        nim, nama, jurusan, ipk = data

        nim_lama = self.tree.item(
            pilihan[0], "values"
        )[0]

        if nim != nim_lama and nim in self.daftar_mahasiswa:
            messagebox.showwarning(
                "Peringatan",
                "NIM baru sudah digunakan!"
            )
            return

        mahasiswa = self.daftar_mahasiswa.pop(nim_lama)

        mahasiswa.nim = nim
        mahasiswa.nama = nama
        mahasiswa.jurusan = jurusan
        mahasiswa.update_ipk(ipk)

        self.daftar_mahasiswa[nim] = mahasiswa

        self.tampilkan_semua()
        self.bersihkan_input()

        messagebox.showinfo(
            "Sukses",
            "Data mahasiswa berhasil diperbarui!"
        )

    # ==================================================
    # 9. FUNGSI CARI MAHASISWA
    # ==================================================

    def cari_mahasiswa(self):

        kata_kunci = self.entry_cari.get().strip().lower()

        if not kata_kunci:
            messagebox.showwarning(
                "Peringatan",
                "Masukkan NIM atau nama mahasiswa!"
            )
            return

        self.tree.delete(*self.tree.get_children())

        ditemukan = False

        for mahasiswa in self.daftar_mahasiswa.values():

            if (kata_kunci in mahasiswa.nim.lower()
                    or kata_kunci in mahasiswa.nama.lower()):

                self.tree.insert(
                    "",
                    tk.END,
                    values=(
                        mahasiswa.nim,
                        mahasiswa.nama,
                        mahasiswa.jurusan,
                        f"{mahasiswa.ipk:.2f}"
                    )
                )

                ditemukan = True

        if not ditemukan:
            messagebox.showinfo(
                "Hasil Pencarian",
                "Mahasiswa tidak ditemukan!"
            )

    # ==================================================
    # 10. FUNGSI FILTER JURUSAN
    # ==================================================

    def filter_mahasiswa(self, event=None):

        jurusan = self.filter_jurusan.get()

        self.tree.delete(*self.tree.get_children())

        for mahasiswa in self.daftar_mahasiswa.values():

            if (jurusan == "Semua Jurusan"
                    or mahasiswa.jurusan == jurusan):

                self.tree.insert(
                    "",
                    tk.END,
                    values=(
                        mahasiswa.nim,
                        mahasiswa.nama,
                        mahasiswa.jurusan,
                        f"{mahasiswa.ipk:.2f}"
                    )
                )

    # ==================================================
    # 11. FUNGSI TAMPILKAN SEMUA MAHASISWA
    # ==================================================

    def tampilkan_semua(self):

        self.tree.delete(*self.tree.get_children())

        for mahasiswa in self.daftar_mahasiswa.values():

            self.tree.insert(
                "",
                tk.END,
                values=(
                    mahasiswa.nim,
                    mahasiswa.nama,
                    mahasiswa.jurusan,
                    f"{mahasiswa.ipk:.2f}"
                )
            )

    # ==================================================
    # 12. MEMILIH DATA MAHASISWA DARI TREEVIEW
    # ==================================================

    def pilih_mahasiswa(self, event):

        pilihan = self.tree.selection()

        if pilihan:

            data = self.tree.item(
                pilihan[0], "values"
            )

            self.bersihkan_input()

            self.entry_nim.insert(0, data[0])
            self.entry_nama.insert(0, data[1])
            self.combo_jurusan.set(data[2])
            self.entry_ipk.insert(0, data[3])

    # ==================================================
    # 13. FUNGSI MEMBERSIHKAN INPUT
    # ==================================================

    def bersihkan_input(self):

        self.entry_nim.delete(0, tk.END)
        self.entry_nama.delete(0, tk.END)
        self.combo_jurusan.set("")
        self.entry_ipk.delete(0, tk.END)

    # ==================================================
    # 14. MENGHITUNG RATA-RATA IPK
    # ==================================================

    def hitung_rata_rata(self):

        if not self.daftar_mahasiswa:
            messagebox.showinfo(
                "Informasi",
                "Belum ada data mahasiswa!"
            )
            return

        total = sum(
            m.ipk for m in self.daftar_mahasiswa.values()
        )

        rata_rata = total / len(self.daftar_mahasiswa)

        messagebox.showinfo(
            "Rata-rata IPK",
            f"Rata-rata IPK mahasiswa: {rata_rata:.2f}"
        )

    # ==================================================
    # 15. MENAMPILKAN IPK TERTINGGI
    # ==================================================

    def ipk_tertinggi(self):

        if not self.daftar_mahasiswa:
            messagebox.showinfo(
                "Informasi",
                "Belum ada data mahasiswa!"
            )
            return

        terbaik = max(
            self.daftar_mahasiswa.values(),
            key=lambda m: m.ipk
        )

        messagebox.showinfo(
            "IPK Tertinggi",
            f"NIM: {terbaik.nim}\n"
            f"Nama: {terbaik.nama}\n"
            f"Jurusan: {terbaik.jurusan}\n"
            f"IPK: {terbaik.ipk:.2f}"
        )

    # ==================================================
    # 16. EXPORT DATA KE FILE TEKS
    # ==================================================

    def export_data(self):

        if not self.daftar_mahasiswa:
            messagebox.showwarning(
                "Peringatan",
                "Tidak ada data untuk diekspor!"
            )
            return

        lokasi = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text Files", "*.txt")],
            initialfile="data_mahasiswa.txt"
        )

        if not lokasi:
            return

        try:
            with open(lokasi, "w", encoding="utf-8") as file:

                file.write("DATA MAHASISWA\n")
                file.write("=" * 60 + "\n")

                for mahasiswa in self.daftar_mahasiswa.values():
                    file.write(mahasiswa.info() + "\n")

            messagebox.showinfo(
                "Sukses",
                "Data mahasiswa berhasil diekspor!"
            )

        except OSError as error:
            messagebox.showerror(
                "Error",
                f"Gagal mengekspor data: {error}"
            )


# ==================================================
# 17. MENJALANKAN APLIKASI
# ==================================================

if __name__ == "__main__":

    root = tk.Tk()

    app = AplikasiMahasiswa(root)

    root.mainloop()
