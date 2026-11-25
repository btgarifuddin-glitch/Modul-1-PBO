
# ==========================================
# RELASI OOP: AGGREGATION, ASSOCIATION,
# DAN COMPOSITION
# ==========================================


# Class Nilai
class Nilai:
    def __init__(self, kode_mk: str, skor: float):
        self.kode_mk = kode_mk
        self.skor = skor


# Class Mahasiswa
class Mahasiswa:
    def __init__(self, nim, nama):
        self.nim = nim
        self.nama = nama
        self.daftar_nilai = []

    def tambah_nilai(self, nilai):
        self.daftar_nilai.append(nilai)

    # Method menghitung rata-rata nilai
    def rata_rata(self):
        if not self.daftar_nilai:
            return 0

        total = sum(n.skor for n in self.daftar_nilai)
        return total / len(self.daftar_nilai)


# Class MataKuliah
class MataKuliah:
    def __init__(self, kode: str, nama: str):
        self.kode = kode
        self.nama = nama


# Class ProgramStudi
class ProgramStudi:
    def __init__(self, nama):
        self.nama = nama
        self.daftar_matakuliah = []

    def tambah_matakuliah(self, mk: MataKuliah):
        self.daftar_matakuliah.append(mk)


# Class Universitas (Composition)
class Universitas:
    def __init__(self, nama):
        self.nama = nama
        self.programs = []

    def buat_program(self, nama_prodi):
        prodi = ProgramStudi(nama_prodi)
        self.programs.append(prodi)
        return prodi


# ==========================================
# FUNGSI REPORT PROGRAM STUDI
# ==========================================

def report_program(prodi: ProgramStudi,
                   semua_mahasiswa: list[Mahasiswa]):

    print("\n" + "=" * 50)
    print(f"PROGRAM STUDI: {prodi.nama}")
    print("=" * 50)

    # Menampilkan daftar mata kuliah
    print("\nDaftar Mata Kuliah:")

    for mk in prodi.daftar_matakuliah:
        print(f"- {mk.kode} : {mk.nama}")

    # Mengambil kode mata kuliah program studi
    kode_prodi = [
        mk.kode for mk in prodi.daftar_matakuliah
    ]

    # Menampilkan nilai mahasiswa
    print("\nDaftar Nilai Mahasiswa:")

    ada_mahasiswa = False

    for m in semua_mahasiswa:

        # Memilih nilai yang sesuai dengan program studi
        relevan = [
            n for n in m.daftar_nilai
            if n.kode_mk in kode_prodi
        ]

        if relevan:
            ada_mahasiswa = True

            print(f"\nNIM  : {m.nim}")
            print(f"Nama : {m.nama}")

            for n in relevan:
                print(
                    f"Nilai {n.kode_mk} : {n.skor}"
                )

            # Menampilkan rata-rata nilai
            rata = sum(n.skor for n in relevan) / len(relevan)

            print(f"Rata-rata Nilai : {rata:.2f}")

    if not ada_mahasiswa:
        print("Belum ada mahasiswa yang memiliki nilai.")

    print("=" * 50)


# ==========================================
# CONTOH PENGGUNAAN PROGRAM
# ==========================================

if __name__ == "__main__":

    # Membuat objek Universitas
    uni = Universitas("SEKOLAH TINGGI TEKNOLOGI BONTANG")

    # Membuat 3 Program Studi
    prodi_ti = uni.buat_program("Teknik Informatika")
    prodi_si = uni.buat_program("Sistem Informasi")
    prodi_mi = uni.buat_program("Manajemen Informatika")

    # ======================================
    # Membuat Mata Kuliah Teknik Informatika
    # ======================================

    mk1 = MataKuliah("TI101", "Pemrograman Dasar")
    mk2 = MataKuliah("TI102", "Struktur Data")

    prodi_ti.tambah_matakuliah(mk1)
    prodi_ti.tambah_matakuliah(mk2)

    # ======================================
    # Membuat Mata Kuliah Sistem Informasi
    # ======================================

    mk3 = MataKuliah("SI101", "Analisis Sistem")
    mk4 = MataKuliah("SI102", "Basis Data")

    prodi_si.tambah_matakuliah(mk3)
    prodi_si.tambah_matakuliah(mk4)

    # ======================================
    # Membuat Mata Kuliah Manajemen Informatika
    # ======================================

    mk5 = MataKuliah("MI101", "Manajemen Data")
    mk6 = MataKuliah("MI102", "Sistem Informasi Manajemen")

    prodi_mi.tambah_matakuliah(mk5)
    prodi_mi.tambah_matakuliah(mk6)

    # ======================================
    # Membuat 3 Mahasiswa
    # ======================================

    m1 = Mahasiswa("23001", "Budi")
    m2 = Mahasiswa("23002", "Siti")
    m3 = Mahasiswa("23003", "Andi")

    semua_mahasiswa = [m1, m2, m3]

    # ======================================
    # Menambahkan Nilai Mahasiswa
    # ======================================

    # Nilai Budi - Teknik Informatika
    m1.tambah_nilai(Nilai("TI101", 85))
    m1.tambah_nilai(Nilai("TI102", 90))

    # Nilai Siti - Sistem Informasi
    m2.tambah_nilai(Nilai("SI101", 88))
    m2.tambah_nilai(Nilai("SI102", 78))

    # Nilai Andi - Manajemen Informatika
    m3.tambah_nilai(Nilai("MI101", 90))
    m3.tambah_nilai(Nilai("MI102", 95))

    # ======================================
    # Menampilkan Informasi Universitas
    # ======================================

    print("=" * 50)
    print("       SISTEM INFORMASI UNIVERSITAS")
    print("=" * 50)

    print("Nama Universitas:", uni.nama)

    print("\nDaftar Program Studi:")

    for prodi in uni.programs:
        print("-", prodi.nama)

    # ======================================
    # Memanggil report_program untuk
    # setiap Program Studi
    # ======================================

    for prodi in uni.programs:
        report_program(prodi, semua_mahasiswa)

    print("\nPROGRAM SELESAI")
