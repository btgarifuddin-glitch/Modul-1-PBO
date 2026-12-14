# ==========================================================
# Modul 3 - D. Tugas Praktikum
# Program OOP: Karyawan, Manager, Programmer, Departemen
# ==========================================================


def rupiah(angka):
    """Format angka menjadi Rupiah, contoh: 8000000 -> Rp 8.000.000"""
    return f"Rp {angka:,.0f}".replace(",", ".")


# ---------- 1. Class Parent: Karyawan ----------
class Karyawan:
    def __init__(self, nama, gaji_pokok):
        self.nama = nama
        self.gaji_pokok = gaji_pokok

    def info_gaji(self):
        return (f"Karyawan   : {self.nama:<8} | "
                f"Gaji Pokok: {rupiah(self.gaji_pokok)}")


# ---------- 2. Child Class: Manager ----------
class Manager(Karyawan):
    def __init__(self, nama, gaji_pokok, tunjangan):
        super().__init__(nama, gaji_pokok)
        self.tunjangan = tunjangan

    def info_gaji(self):                              # override
        total = self.gaji_pokok + self.tunjangan
        return (f"Manager    : {self.nama:<8} | "
                f"Gaji Pokok: {rupiah(self.gaji_pokok)} | "
                f"Tunjangan: {rupiah(self.tunjangan)} | "
                f"Gaji Total: {rupiah(total)}")


# ---------- 3. Child Class: Programmer ----------
class Programmer(Karyawan):
    def __init__(self, nama, gaji_pokok, bonus):
        super().__init__(nama, gaji_pokok)
        self.bonus = bonus

    def info_gaji(self):                              # override
        total = self.gaji_pokok + self.bonus
        return (f"Programmer : {self.nama:<8} | "
                f"Gaji Pokok: {rupiah(self.gaji_pokok)} | "
                f"Bonus: {rupiah(self.bonus)} | "
                f"Gaji Total: {rupiah(total)}")


# ---------- 4. Composition: Departemen ----------
class Departemen:
    def __init__(self, nama):
        self.nama = nama
        self.daftar_karyawan = []                     # list of objects

    def tambah_karyawan(self, karyawan):
        self.daftar_karyawan.append(karyawan)
        print(f"[+] {karyawan.nama} ditambahkan ke departemen {self.nama}")

    def tampilkan_karyawan(self):
        print(f"\n=== Daftar Karyawan Departemen {self.nama} ===")
        for no, k in enumerate(self.daftar_karyawan, start=1):
            print(f"{no}. {k.info_gaji()}")           # polymorphism


# ---------- 5. Instansiasi ----------
# a. Buat 2 Manager dan 2 Programmer
manager1 = Manager("Andi", 10_000_000, 3_000_000)
manager2 = Manager("Rina", 11_000_000, 3_500_000)
programmer1 = Programmer("Budi", 8_000_000, 2_000_000)
programmer2 = Programmer("Sari", 8_500_000, 2_500_000)

# b. Tambahkan ke dalam departemen
it = Departemen("IT")
print("=== Menambah Karyawan ===")
it.tambah_karyawan(manager1)
it.tambah_karyawan(manager2)
it.tambah_karyawan(programmer1)
it.tambah_karyawan(programmer2)

# c. Tampilkan info gaji semua karyawan
it.tampilkan_karyawan()
