class Kendaraan:
    # Class attribute
    bahan_bakar = "Bensin"

    # Constructor
    def __init__(self, merk, warna, tahun):
        # Instance attributes
        self.merk = merk
        self.warna = warna
        self.tahun = tahun

    # Method untuk menampilkan informasi kendaraan
    def info_kendaraan(self):
        return f"Kendaraan {self.merk}, warna {self.warna}, tahun {self.tahun}"


# Instansiasi object
kendaraan1 = Kendaraan("Toyota", "Hitam", 2023)
kendaraan2 = Kendaraan("Honda", "Merah", 2022)
kendaraan3 = Kendaraan("Yamaha", "Biru", 2024)


# Menampilkan informasi kendaraan
print("=== DATA KENDARAAN ===")
print(kendaraan1.info_kendaraan())
print(kendaraan2.info_kendaraan())
print(kendaraan3.info_kendaraan())


# Mengakses class attribute
print("\n=== CLASS ATTRIBUTE ===")
print("Bahan bakar kendaraan:", Kendaraan.bahan_bakar)


# Mengakses instance attribute
print("\n=== INSTANCE ATTRIBUTE ===")
print("Merk kendaraan 1:", kendaraan1.merk)
print("Warna kendaraan 1:", kendaraan1.warna)
print("Tahun kendaraan 1:", kendaraan1.tahun)


# Demonstrasi perbedaan class dan instance attribute
print("\n=== PERBEDAAN ATTRIBUTE ===")
print("Bahan bakar kendaraan 1:", kendaraan1.bahan_bakar)
print("Bahan bakar kendaraan 2:", kendaraan2.bahan_bakar)

# Mengubah attribute pada satu object saja
kendaraan2.bahan_bakar = "Listrik"

print("\nSetelah bahan bakar kendaraan 2 diubah:")
print("Class attribute:", Kendaraan.bahan_bakar)
print("Kendaraan 1:", kendaraan1.bahan_bakar)
print("Kendaraan 2:", kendaraan2.bahan_bakar)