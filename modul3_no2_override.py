# ==========================================================
# Modul 3 - C.2 Method Overriding
# ==========================================================

# ---------- Contoh Kode: Overriding Method ----------
class Hewan:
    def bersuara(self):
        return "Hewan bersuara"


class Kucing(Hewan):
    def bersuara(self):
        return "Meow!"


class Anjing(Hewan):
    def bersuara(self):
        return "Woof!"


# Polymorphism dalam aksi
hewan_list = [Hewan(), Kucing(), Anjing()]

print("=== Contoh: Overriding Method ===")
for h in hewan_list:
    print(h.bersuara())


# ---------- Latihan Praktikum ----------
import math


class Bentuk:
    def luas(self):
        return 0


class Persegi(Bentuk):
    def __init__(self, sisi):
        self.sisi = sisi0

    def luas(self):                       # override
        return self.sisi ** 2


class Lingkaran(Bentuk):
    def __init__(self, jari_jari):
        self.jari_jari = jari_jari

    def luas(self):                       # override
        return math.pi * self.jari_jari ** 2


bentuk_list = [Bentuk(), Persegi(5), Lingkaran(7)]

print("\n=== Latihan: Luas Bentuk ===")
for b in bentuk_list:
    print(f"Luas {type(b).__name__:<10}: {b.luas():.2f}")
