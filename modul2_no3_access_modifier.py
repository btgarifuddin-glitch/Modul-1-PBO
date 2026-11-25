
class Mahasiswa:
    def __init__(self, nim, nama, semester, ipk):
        self.nim = nim              # public
        self.nama = nama            # public
        self._semester = semester   # protected
        self.__ipk = ipk            # private

    # Getter protected
    def get_semester(self):
        return self._semester

    # Setter protected
    def set_semester(self, semester_baru):
        if semester_baru < 1:
            raise ValueError("Semester minimal adalah 1")

        self._semester = semester_baru

    # Getter private
    def get_ipk(self):
        return self.__ipk

    # Setter private
    def set_ipk(self, ipk_baru):
        if not (0.0 <= ipk_baru <= 4.0):
            raise ValueError("IPK harus antara 0.0 sampai 4.0")

        self.__ipk = round(ipk_baru, 2)


# Contoh penggunaan
if __name__ == "__main__":

    # Membuat 2 objek Mahasiswa
    m1 = Mahasiswa("23001", "Budi", 3, 3.50)
    m2 = Mahasiswa("23002", "Siti", 5, 3.80)

    # Menampilkan data mahasiswa pertama
    print("================================")
    print("       DATA MAHASISWA")
    print("================================")

    print("\nMahasiswa 1")
    print("NIM      :", m1.nim)
    print("Nama     :", m1.nama)
    print("Semester :", m1.get_semester())
    print("IPK      :", m1.get_ipk())

    # Menampilkan data mahasiswa kedua
    print("\nMahasiswa 2")
    print("NIM      :", m2.nim)
    print("Nama     :", m2.nama)
    print("Semester :", m2.get_semester())
    print("IPK      :", m2.get_ipk())

    # Mengubah semester dan IPK mahasiswa pertama
    print("\n================================")
    print("       PERUBAHAN DATA")
    print("================================")

    m1.set_semester(4)
    m1.set_ipk(3.75)

    print("\nData Budi setelah diubah:")
    print("Semester baru :", m1.get_semester())
    print("IPK baru      :", m1.get_ipk())

    # Mengubah semester dan IPK mahasiswa kedua
    m2.set_semester(6)
    m2.set_ipk(3.90)

    print("\nData Siti setelah diubah:")
    print("Semester baru :", m2.get_semester())
    print("IPK baru      :", m2.get_ipk())

    print("\n================================")
    print("       PROGRAM SELESAI")
    print("================================")
