class Mahasiswa:
    def __init__(self, nama, nilai):
        self.nama = nama
        self.nilai = nilai

    def __str__(self):
        return f"Nama: {self.nama}, Nilai: {self.nilai}"

    def __gt__(self, other):
        return self.nilai > other.nilai

    def __add__(self, other):
        return self.nilai + other.nilai

    def __mul__(self, faktor):
        return self.nilai * faktor

    # Latihan b: panjang nama mahasiswa
    def __len__(self):
        return len(self.nama)

    # Latihan c: sama jika nilai sama
    def __eq__(self, other):
        return self.nilai == other.nilai

    # __eq__ membuat objek unhashable, jadi __hash__ ditambahkan
    def __hash__(self):
        return hash(self.nilai)


# ===== Contoh penggunaan (Latihan a) =====
a = Mahasiswa("Pouster", 80)
b = Mahasiswa("Ahmad", 90)

print(a)
print(b)

if b > a:
    print(f"{b.nama} memiliki nilai lebih tinggi")

print("Total nilai:", a + b)
print("Nilai Ahmad x 2 =", b * 2)

# ===== Latihan d =====
m1 = Mahasiswa("Budi", 85)
m2 = Mahasiswa("Siti", 85)
m3 = Mahasiswa("Rina", 70)

print("\n--- Representasi string ---")
print(m1)
print(m2)
print(m3)

print("\n--- Panjang nama (__len__) ---")
print(f"len(m1) -> {len(m1)}")
print(f"len(m3) -> {len(m3)}")

print("\n--- Perbandingan nilai (==) ---")
print("m1 == m2 :", m1 == m2)
print("m1 == m3 :", m1 == m3)

print("\n--- Operasi matematika ---")
print("m1 + m2 =", m1 + m2)
print("m1 * 2  =", m1 * 2)

print("\n--- Sorted (tanpa __lt__) ---")
list_mahasiswa = [m1, m2, m3, a, b]
hasil = sorted(list_mahasiswa, key=lambda x: x.nilai)
for m in hasil:
    print(m)