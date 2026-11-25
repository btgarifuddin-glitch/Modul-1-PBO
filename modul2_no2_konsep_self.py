
class MataKuliah:
    def __init__(self, kode, nama):
        self.kode = kode
        self.nama = nama
        self.mahasiswa = []

    def tambah_mahasiswa(self, mhs):
        self.mahasiswa.append(mhs)

    def daftar_mahasiswa(self):
        return [m.nama for m in self.mahasiswa]

    # Method tambahan untuk menghitung jumlah mahasiswa
    def jumlah_mahasiswa(self):
        return len(self.mahasiswa)


class Mahasiswa:
    def __init__(self, nim, nama):
        self.nim = nim
        self.nama = nama


# Contoh penggunaan

# Membuat 2 mata kuliah
mk1 = MataKuliah("MTI101", "Pemrograman Dasar")
mk2 = MataKuliah("MTI102", "Basis Data")

# Membuat 3 mahasiswa
m1 = Mahasiswa("23001", "Budi")
m2 = Mahasiswa("23002", "Siti")
m3 = Mahasiswa("23003", "Andi")

# Mendaftarkan mahasiswa ke mata kuliah pertama
mk1.tambah_mahasiswa(m1)
mk1.tambah_mahasiswa(m2)
mk1.tambah_mahasiswa(m3)

# Mendaftarkan mahasiswa ke mata kuliah kedua
mk2.tambah_mahasiswa(m1)
mk2.tambah_mahasiswa(m2)
mk2.tambah_mahasiswa(m3)


# Menampilkan hasil mata kuliah pertama
print("================================")
print("        DATA MATA KULIAH")
print("================================")

print("\nKode Mata Kuliah :", mk1.kode)
print("Nama Mata Kuliah :", mk1.nama)
print("Daftar Mahasiswa :", mk1.daftar_mahasiswa())
print("Jumlah Mahasiswa :", mk1.jumlah_mahasiswa())

# Menampilkan hasil mata kuliah kedua
print("\nKode Mata Kuliah :", mk2.kode)
print("Nama Mata Kuliah :", mk2.nama)
print("Daftar Mahasiswa :", mk2.daftar_mahasiswa())
print("Jumlah Mahasiswa :", mk2.jumlah_mahasiswa())

print("\n================================")
print("       PROGRAM SELESAI")
print("================================")
