# Class Dosen
class Dosen:
    def __init__(self, nama, nidn):
        self.nama = nama
        self.nidn = nidn

    # Method untuk mengajar mata kuliah
    def ajar_mata_kuliah(self, mata_kuliah):
        return f"Dosen {self.nama} dengan NIDN {self.nidn} mengajar mata kuliah {mata_kuliah}"


# Pembuatan object dosen
dosen1 = Dosen("Muhammad Arya Pratama", "202512011")
dosen2 = Dosen("Lauren", "my girlfriend")


# Memanggil method masing-masing object
print("=== DATA DOSEN ===")
print(dosen1.ajar_mata_kuliah("Pemrograman Python"))
print(dosen2.ajar_mata_kuliah("Basis Data"))