class Pelanggan:
    def __init__(self, id_pelanggan, nama, email):
        self.id_pelanggan = id_pelanggan
        self.nama = nama
        self.email = email

    def info(self):
        return f"{self.id_pelanggan} | {self.nama} | {self.email}"


# Dictionary untuk menyimpan pelanggan
daftar_pelanggan = {
    "P001": Pelanggan("P001", "Andi", "andi@gmail.com"),
    "P002": Pelanggan("P002", "Budi", "budi@gmail.com"),
    "P003": Pelanggan("P003", "Citra", "citra@gmail.com")
}


# Fungsi menambah pelanggan
def tambah_pelanggan(id_pelanggan, nama, email):
    if id_pelanggan in daftar_pelanggan:
        print("ID pelanggan sudah digunakan!")
    else:
        daftar_pelanggan[id_pelanggan] = Pelanggan(
            id_pelanggan, nama, email
        )
        print("Pelanggan berhasil ditambahkan!")


# Fungsi menghapus pelanggan
def hapus_pelanggan(id_pelanggan):
    if id_pelanggan in daftar_pelanggan:
        del daftar_pelanggan[id_pelanggan]
        print("Pelanggan berhasil dihapus!")
    else:
        print("Pelanggan tidak ditemukan!")


# Fungsi mencari pelanggan
def cari_pelanggan(id_pelanggan):
    if id_pelanggan in daftar_pelanggan:
        print("Pelanggan ditemukan:")
        print(daftar_pelanggan[id_pelanggan].info())
    else:
        print("Pelanggan tidak ditemukan!")


# Fungsi menampilkan semua pelanggan
def tampilkan_pelanggan():
    print("\n=== DAFTAR PELANGGAN ===")

    for id_pelanggan, pelanggan in daftar_pelanggan.items():
        print(pelanggan.info())


# Program utama
print("=== SISTEM DATA PELANGGAN ===")

tampilkan_pelanggan()

print("\n=== TAMBAH PELANGGAN ===")
tambah_pelanggan("P004", "Dina", "dina@gmail.com")

print("\n=== CARI PELANGGAN ===")
cari_pelanggan("P002")

print("\n=== HAPUS PELANGGAN ===")
hapus_pelanggan("P001")

tampilkan_pelanggan()