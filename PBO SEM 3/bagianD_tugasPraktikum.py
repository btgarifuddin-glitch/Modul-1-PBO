
class Mahasiswa:

    # Class Attribute
    universitas = "STITEK Bontang"

    # Constructor
    def __init__(self, nama, nim, jurusan, ipk=0.0):
        # Instance Attributes
        self.nama = nama
        self.nim = nim
        self.jurusan = jurusan
        self.ipk = ipk

    # Method perkenalan diri
    def perkenalan_diri(self):
        print("\n=== PERKENALAN MAHASISWA ===")
        print(f"Nama       : {self.nama}")
        print(f"NIM        : {self.nim}")
        print(f"Jurusan    : {self.jurusan}")
        print(f"IPK        : {self.ipk}")
        print(f"Universitas: {Mahasiswa.universitas}")

    # Method update IPK
    def update_ipk(self, ipk_baru):
        self.ipk = ipk_baru
        print(f"IPK {self.nama} berhasil diperbarui menjadi {self.ipk}")

    # Method predikat kelulusan
    def predikat_kelulusan(self):
        if self.ipk >= 3.5:
            return "Cum Laude"
        elif self.ipk >= 3.0:
            return "Sangat Memuaskan"
        elif self.ipk >= 2.5:
            return "Memuaskan"
        elif self.ipk >= 2.0:
            return "Lulus"
        else:
            return "Tidak Lulus"


# =================================
# INSTANSIASI 3 OBJECT MAHASISWA
# =================================

mahasiswa1 = Mahasiswa(
    "Andi Saputra",
    "2024001",
    "Teknik Informatika",
    3.80
)

mahasiswa2 = Mahasiswa(
    "Budi Santoso",
    "2024002",
    "Sistem Informasi",
    3.20
)

mahasiswa3 = Mahasiswa(
    "Citra Lestari",
    "2024003",
    "Teknik Informatika",
    2.70
)


# =================================
# DEMONSTRASI METHOD PERKENALAN DIRI
# =================================

print("================================")
print("   DATA MAHASISWA STITEK BONTANG")
print("================================")

mahasiswa1.perkenalan_diri()
mahasiswa2.perkenalan_diri()
mahasiswa3.perkenalan_diri()


# =================================
# DEMONSTRASI METHOD UPDATE IPK
# =================================

print("\n================================")
print("          UPDATE IPK")
print("================================")

mahasiswa1.update_ipk(3.95)
mahasiswa2.update_ipk(3.50)
mahasiswa3.update_ipk(3.10)


# =================================
# DEMONSTRASI PREDIKAT KELULUSAN
# =================================

print("\n================================")
print("       PREDIKAT KELULUSAN")
print("================================")

print(f"{mahasiswa1.nama}: {mahasiswa1.predikat_kelulusan()}")
print(f"{mahasiswa2.nama}: {mahasiswa2.predikat_kelulusan()}")
print(f"{mahasiswa3.nama}: {mahasiswa3.predikat_kelulusan()}")


# =================================
# DEMONSTRASI CLASS ATTRIBUTE
# =================================

print("\n================================")
print("       CLASS ATTRIBUTE")
print("================================")

print("Universitas:", Mahasiswa.universitas)
