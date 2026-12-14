# ==========================================================
# Modul 3 - C.3 Polymorphism & Duck Typing
# ==========================================================

# ---------- Contoh Kode: Duck Typing ----------
class Burung:
    def terbang(self):
        return "Burung terbang tinggi"


class Pesawat:
    def terbang(self):
        return "Pesawat lepas landas"


def uji_terbang(obj):
    print(obj.terbang())


b = Burung()
p = Pesawat()

print("=== Contoh: Duck Typing ===")
uji_terbang(b)
uji_terbang(p)


# ---------- Latihan Praktikum ----------
class Laptop:
    def nyalakan(self):
        return "Laptop menyala"


class Smartphone:
    def nyalakan(self):
        return "Smartphone menyala"


def tes_nyala(obj):
    print(obj.nyalakan())


print("\n=== Latihan: Laptop & Smartphone ===")
tes_nyala(Laptop())
tes_nyala(Smartphone())
