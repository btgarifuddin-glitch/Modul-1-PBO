class Buku:
    def __init__(self, judul, penulis, tahun):
        self.judul = judul
        self.penulis = penulis
        self.tahun = tahun

    def info(self):
        return f"{self.judul} - {self.penulis} ({self.tahun})"


# Membuat list berisi 5 objek buku
daftar_buku = [
    Buku("Laskar Pelangi", "Andrea Hirata", 2005),
    Buku("Bumi", "Tere Liye", 2014),
    Buku("Negeri 5 Menara", "Ahmad Fuadi", 2009),
    Buku("Ronggeng Dukuh Paruk", "Ahmad Tohari", 1982),
    Buku("Pulang", "Tere Liye", 2015)
]


# Menampilkan semua buku
print("=== DAFTAR BUKU ===")
for buku in daftar_buku:
    print(buku.info())


# Fungsi mencari buku berdasarkan penulis
def cari_buku(nama_penulis):
    hasil = []

    for buku in daftar_buku:
        if nama_penulis.lower() in buku.penulis.lower():
            hasil.append(buku)

    return hasil


# Menampilkan hasil pencarian
print("\n=== HASIL PENCARIAN ===")

pencarian = input("Masukkan nama penulis: ")
hasil = cari_buku(pencarian)

if hasil:
    for buku in hasil:
        print(buku.info())
else:
    print("Buku tidak ditemukan.")