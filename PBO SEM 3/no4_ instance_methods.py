
class ManagerInventori:

    # Constructor
    def __init__(self):
        self.inventori = {}

    # Method untuk menambahkan barang
    def tambah_barang(self, nama_barang, jumlah):
        if jumlah > 0:
            if nama_barang in self.inventori:
                self.inventori[nama_barang] += jumlah
            else:
                self.inventori[nama_barang] = jumlah

            return f"Berhasil menambahkan {jumlah} {nama_barang}. Stok: {self.inventori[nama_barang]}"
        return "Jumlah barang harus positif"

    # Method untuk menghapus atau mengurangi barang
    def hapus_barang(self, nama_barang, jumlah):
        if nama_barang not in self.inventori:
            return f"Barang {nama_barang} tidak ditemukan"

        if jumlah <= 0:
            return "Jumlah pengurangan harus positif"

        if jumlah <= self.inventori[nama_barang]:
            self.inventori[nama_barang] -= jumlah

            if self.inventori[nama_barang] == 0:
                del self.inventori[nama_barang]
                return f"Berhasil menghapus {nama_barang} dari inventori"

            return f"Berhasil mengurangi {jumlah} {nama_barang}. Stok: {self.inventori[nama_barang]}"

        return "Stok barang tidak mencukupi"

    # Method untuk melihat seluruh inventori
    def lihat_inventori(self):
        print("\n=== DAFTAR INVENTORI BARANG ===")

        if not self.inventori:
            print("Inventori masih kosong")
        else:
            for nama_barang, jumlah in self.inventori.items():
                print(f"{nama_barang}: {jumlah} unit")


# Testing program
inventori = ManagerInventori()

# Menambahkan barang
print(inventori.tambah_barang("Laptop", 10))
print(inventori.tambah_barang("Mouse", 20))
print(inventori.tambah_barang("Keyboard", 15))

# Menambahkan stok barang yang sudah ada
print(inventori.tambah_barang("Laptop", 5))

# Mengurangi stok barang
print(inventori.hapus_barang("Mouse", 5))

# Mengurangi stok yang tidak mencukupi
print(inventori.hapus_barang("Keyboard", 20))

# Menghapus barang sampai stok habis
print(inventori.hapus_barang("Laptop", 15))

# Menampilkan seluruh inventori
inventori.lihat_inventori()
