from abc import ABC, abstractmethod
import math


class Bentuk(ABC):
    @abstractmethod
    def luas(self):
        pass

    @abstractmethod
    def keliling(self):
        pass


class Lingkaran(Bentuk):
    def __init__(self, jari_jari):
        self.jari_jari = jari_jari

    def luas(self):
        return math.pi * (self.jari_jari ** 2)

    def keliling(self):
        return 2 * math.pi * self.jari_jari


class PersegiPanjang(Bentuk):
    # Latihan d: tambah parameter warna
    def __init__(self, panjang, lebar, warna):
        self.panjang = panjang
        self.lebar = lebar
        self.warna = warna

    def luas(self):
        return self.panjang * self.lebar

    def keliling(self):
        return 2 * (self.panjang + self.lebar)

    def info(self):
        return (f"Persegi Panjang -> panjang: {self.panjang}, "
                f"lebar: {self.lebar}, warna: {self.warna}")


# Latihan b: class Persegi dengan atribut sisi
class Persegi(Bentuk):
    def __init__(self, sisi):
        self.sisi = sisi

    def luas(self):
        return self.sisi ** 2

    def keliling(self):
        return 4 * self.sisi


# ===== Contoh penggunaan (Latihan a) =====
l = Lingkaran(5)
p = PersegiPanjang(4, 3, "Merah")

print("=== Lingkaran ===")
print(f"Luas Lingkaran: {l.luas():.2f}")
print(f"Keliling Lingkaran: {l.keliling():.2f}")

print("\n=== Persegi Panjang ===")
print(p.info())                       # Latihan d: warna tampil di info objek
print(f"Luas Persegi Panjang: {p.luas()}")
print(f"Keliling Persegi Panjang: {p.keliling()}")

# ===== Latihan c: instansiasi Persegi =====
s = Persegi(6)
print("\n=== Persegi ===")
print(f"Sisi Persegi: {s.sisi}")
print(f"Luas Persegi: {s.luas()}")
print(f"Keliling Persegi: {s.keliling()}")

# ===== Bukti abstract class tidak bisa diinstansiasi =====
print("\n=== Uji instansiasi abstract class ===")
try:
    b = Bentuk()
except TypeError as e:
    print("Error:", e)