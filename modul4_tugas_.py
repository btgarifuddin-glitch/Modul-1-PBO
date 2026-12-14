from abc import ABC, abstractmethod


# ===== 4. Custom Exception =====
class PoinTidakValidError(Exception):
    """Dilempar jika poin bernilai negatif."""
    pass


# ===== 1. Abstraction =====
class Pengguna(ABC):
    def __init__(self, nama):
        self.nama = nama

    @abstractmethod
    def akses(self):
        pass


class Member(Pengguna):
    def __init__(self, nama, poin):
        super().__init__(nama)
        if poin < 0:
            raise PoinTidakValidError("Poin tidak boleh negatif!")
        self.poin = poin

    def akses(self):
        return (f"Hak akses {self.nama}: dapat melihat katalog, "
                f"menukar poin, dan mendapat diskon member.")

    # ===== 2. Special Methods =====
    def __str__(self):
        return f"Member: {self.nama} – Poin: {self.poin}"

    def __add__(self, other):
        return self.poin + other.poin

    def __len__(self):
        return len(self.nama)


# ===== 3. Exception Handling =====
def input_member(urutan):
    """Meminta nama dan poin, ulangi sampai input valid, lalu kembalikan Member."""
    nama = input(f"\nMasukkan nama member ke-{urutan}: ").strip()
    while nama == "":
        print("Kesalahan: nama tidak boleh kosong!")
        nama = input(f"Masukkan nama member ke-{urutan}: ").strip()

    while True:
        try:
            teks = input(f"Masukkan poin {nama}: ").strip()
            if teks == "":
                raise ValueError("Input poin tidak boleh kosong!")
            poin = int(teks)           # ValueError jika bukan angka
            return Member(nama, poin)  # PoinTidakValidError jika poin < 0
        except PoinTidakValidError as e:
            print("Kesalahan poin:", e)
        except ValueError as e:
            if "invalid literal" in str(e):
                print("Kesalahan: poin harus berupa angka bulat!")
            else:
                print("Kesalahan:", e)


# ===== Program utama =====
if __name__ == "__main__":
    print("=== Program Member ===")

    m1 = input_member(1)
    m2 = input_member(2)

    print("\n=== Hasil ===")
    print("Info Member 1 :", m1)
    print("Info Member 2 :", m2)
    print(m1.akses())
    print(m2.akses())
    print("Jumlah poin (m1 + m2) :", m1 + m2)
    print(f"Panjang nama (len(m1)) : {len(m1)}")

    # Bukti abstract class tidak bisa diinstansiasi
    try:
        Pengguna("Test")
    except TypeError as e:
        print("\nUji abstract class:", e)