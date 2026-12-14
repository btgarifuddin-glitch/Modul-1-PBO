# ==========================================================
# Modul 3 - C.4 Composition (Relasi Lanjutan)
# ==========================================================

# ---------- Contoh Kode: Composition ----------
class Mesin:
    def __init__(self, jenis):
        self.jenis = jenis

    def hidupkan(self):
        return f"Mesin {self.jenis} hidup"


class Mobil:
    def __init__(self, merk, mesin):
        self.merk = merk
        self.mesin = mesin   # Composition

    def info(self):
        return f"Mobil {self.merk} dengan {self.mesin.hidupkan()}"


mesin = Mesin("Bensin")
mobil = Mobil("Honda", mesin)

print("=== Contoh: Composition ===")
print(mobil.info())


# ---------- Latihan Praktikum ----------
class Penulis:
    def __init__(self, nama):
        self.nama = nama


class Buku:
    def __init__(self, judul, penulis):
        self.judul = judul
        self.penulis = penulis   # Composition: Buku has-a Penulis

    def info(self):
        return f"Buku '{self.judul}' ditulis oleh {self.penulis.nama}"


penulis = Penulis("Andrea Hirata")
buku = Buku("Laskar Pelangi", penulis)

print("\n=== Latihan: Buku & Penulis ===")
print(buku.info())
print("Akses data penulis dari objek buku:", buku.penulis.nama)
