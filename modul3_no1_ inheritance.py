# ==========================================================
# Modul 3 - C.1 Inheritance (Pewarisan)
# ==========================================================

# ---------- Contoh Kode: Single Inheritance ----------
class Kendaraan:
    def __init__(self, merk, tahun):
        self.merk = merk
        self.tahun = tahun

    def info(self):
        return f"Kendaraan: {self.merk} ({self.tahun})"


class Mobil(Kendaraan):
    def __init__(self, merk, tahun, jumlah_pintu):
        super().__init__(merk, tahun)
        self.jumlah_pintu = jumlah_pintu

    def info(self):
        return f"Mobil: {self.merk}, {self.jumlah_pintu} pintu ({self.tahun})"


# Instansiasi
k = Kendaraan("Yamaha", 2020)
m = Mobil("Toyota", 2022, 4)

print("=== Contoh: Single Inheritance ===")
print(k.info())
print(m.info())


# ---------- Latihan Praktikum ----------
class Person:
    def __init__(self, nama, umur):
        self.nama = nama
        self.umur = umur

    def info(self):
        return f"Nama: {self.nama}, Umur: {self.umur} tahun"


class Mahasiswa(Person):
    def __init__(self, nama, umur, nim):
        super().__init__(nama, umur)   # inisialisasi atribut parent class
        self.nim = nim

    def info(self):
        return f"Mahasiswa -> {super().info()}, NIM: {self.nim}"


# Instansiasi objek dan panggil method info()
p = Person("Budi", 40)
mhs = Mahasiswa("Siti", 20, "2025001")

print("\n=== Latihan: Person & Mahasiswa ===")
print(p.info())
print(mhs.info())
