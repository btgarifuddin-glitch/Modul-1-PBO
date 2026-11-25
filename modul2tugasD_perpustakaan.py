
# ==================================================
# PROGRAM OOP PERPUSTAKAAN SEDERHANA
# ==================================================

from datetime import date


# ==================================================
# CLASS BUKU
# ==================================================

class Buku:
    def __init__(self, judul, penulis, kode_buku, stok, lokasi_rak):
        # Atribut Public
        self.judul = judul
        self.penulis = penulis
        self.kode_buku = kode_buku

        # Atribut Protected
        self._stok = stok

        # Atribut Private
        self.__lokasi_rak = lokasi_rak

    # Getter lokasi rak
    def get_lokasi_rak(self):
        return self.__lokasi_rak

    # Setter lokasi rak
    def set_lokasi_rak(self, lokasi_baru):
        if not lokasi_baru:
            raise ValueError("Lokasi rak tidak boleh kosong")

        self.__lokasi_rak = lokasi_baru

    # Menambah stok buku
    def tambah_stok(self, jumlah):
        if jumlah <= 0:
            raise ValueError("Jumlah stok harus positif")

        self._stok += jumlah

    # Mengurangi stok buku
    def kurangi_stok(self, jumlah=1):
        if jumlah <= 0:
            raise ValueError("Jumlah harus positif")

        if jumlah > self._stok:
            raise ValueError("Stok buku tidak mencukupi")

        self._stok -= jumlah

    # Menampilkan informasi buku
    def info_buku(self):
        print("Kode Buku  :", self.kode_buku)
        print("Judul      :", self.judul)
        print("Penulis    :", self.penulis)
        print("Stok       :", self._stok)
        print("Lokasi Rak :", self.get_lokasi_rak())


# ==================================================
# CLASS PEMINJAMAN
# ==================================================

class Peminjaman:
    def __init__(self, buku, tanggal_pinjam):
        self.kode_buku = buku.kode_buku
        self.tanggal_pinjam = tanggal_pinjam
        self.tanggal_kembali = "-"
        self.status = "Dipinjam"

        # Association dengan objek Buku
        self.buku = buku

    # Mengembalikan buku
    def kembalikan(self):
        if self.status == "Dipinjam":
            self.tanggal_kembali = date.today().strftime("%d-%m-%Y")
            self.status = "Dikembalikan"
            self.buku.tambah_stok(1)
            return True

        return False

    # Menampilkan informasi peminjaman
    def info_peminjaman(self):
        print("Kode Buku       :", self.kode_buku)
        print("Judul Buku      :", self.buku.judul)
        print("Tanggal Pinjam  :", self.tanggal_pinjam)
        print("Tanggal Kembali :", self.tanggal_kembali)
        print("Status          :", self.status)


# ==================================================
# CLASS ANGGOTA
# ==================================================

class Anggota:
    def __init__(self, id_anggota, nama, maks_pinjam=2):
        # Atribut Public
        self.id_anggota = id_anggota
        self.nama = nama

        # Atribut Protected
        self._maks_pinjam = maks_pinjam

        # Atribut Private
        self.__status_aktif = True

        # Aggregation: daftar objek Peminjaman
        self.daftar_peminjaman = []

    # Getter status anggota
    def get_status(self):
        return self.__status_aktif

    # Setter status anggota
    def set_status(self, status_baru):
        self.__status_aktif = bool(status_baru)

    # Method meminjam buku
    def pinjam_buku(self, buku):
        if not self.get_status():
            print(f"{self.nama} tidak aktif dan tidak dapat meminjam buku.")
            return

        if self._maks_pinjam <= 0:
            print("Batas peminjaman tidak valid.")
            return

        # Menghitung buku yang masih dipinjam
        jumlah_dipinjam = sum(
            1 for p in self.daftar_peminjaman
            if p.status == "Dipinjam"
        )

        if jumlah_dipinjam >= self._maks_pinjam:
            print(f"{self.nama} sudah mencapai batas peminjaman.")
            return

        if buku._stok <= 0:
            print(f"Stok buku {buku.judul} sedang kosong.")
            return

        # Mengurangi stok buku
        buku.kurangi_stok(1)

        # Membuat objek peminjaman
        transaksi = Peminjaman(
            buku,
            date.today().strftime("%d-%m-%Y")
        )

        self.daftar_peminjaman.append(transaksi)

        print(
            f"{self.nama} berhasil meminjam buku: {buku.judul}"
        )

    # Method mengembalikan buku
    def kembalikan_buku(self, kode_buku):
        for peminjaman in self.daftar_peminjaman:
            if (
                peminjaman.kode_buku == kode_buku
                and peminjaman.status == "Dipinjam"
            ):
                peminjaman.kembalikan()

                print(
                    f"{self.nama} berhasil mengembalikan "
                    f"buku: {peminjaman.buku.judul}"
                )
                return

        print(
            f"Transaksi peminjaman buku {kode_buku} "
            "tidak ditemukan."
        )

    # Menampilkan informasi anggota
    def info_anggota(self):
        print("ID Anggota :", self.id_anggota)
        print("Nama       :", self.nama)
        print(
            "Status     :",
            "Aktif" if self.get_status() else "Tidak Aktif"
        )
        print("Maksimal Pinjam :", self._maks_pinjam)

    # Menampilkan daftar peminjaman anggota
    def tampilkan_peminjaman(self):
        print(f"\nDaftar Peminjaman {self.nama}:")

        if not self.daftar_peminjaman:
            print("Belum ada peminjaman.")
            return

        for nomor, peminjaman in enumerate(
            self.daftar_peminjaman, start=1
        ):
            print(f"\nPeminjaman ke-{nomor}")
            peminjaman.info_peminjaman()


# ==================================================
# CLASS PERPUSTAKAAN
# ==================================================

class Perpustakaan:
    def __init__(self, nama):
        self.nama = nama

        # Composition: Perpustakaan mengelola objek Buku
        self.daftar_buku = []

    # Membuat dan menambahkan buku
    def tambah_buku(
        self, judul, penulis, kode_buku, stok, lokasi_rak
    ):
        buku = Buku(
            judul, penulis, kode_buku, stok, lokasi_rak
        )

        self.daftar_buku.append(buku)
        return buku

    # Mencari buku berdasarkan kode
    def cari_buku(self, kode_buku):
        for buku in self.daftar_buku:
            if buku.kode_buku == kode_buku:
                return buku

        return None

    # Menampilkan seluruh buku
    def tampilkan_buku(self):
        print("\n" + "=" * 55)
        print("              DAFTAR BUKU PERPUSTAKAAN")
        print("=" * 55)

        for nomor, buku in enumerate(
            self.daftar_buku, start=1
        ):
            print(f"\nBuku ke-{nomor}")
            buku.info_buku()
            print("-" * 55)


# ==================================================
# PROGRAM UTAMA
# ==================================================

if __name__ == "__main__":

    # Membuat objek perpustakaan
    perpustakaan = Perpustakaan(
        "Perpustakaan Sekolah Tinggi Teknologi Bontang"
    )

    # --------------------------------------------------
    # 1. MEMBUAT 3 BUKU
    # --------------------------------------------------

    buku1 = perpustakaan.tambah_buku(
        "Laskar Pelangi",
        "Andrea Hirata",
        "B001",
        3,
        "Rak A1"
    )

    buku2 = perpustakaan.tambah_buku(
        "Bumi",
        "Tere Liye",
        "B002",
        2,
        "Rak A2"
    )

    buku3 = perpustakaan.tambah_buku(
        "Negeri 5 Menara",
        "Ahmad Fuadi",
        "B003",
        4,
        "Rak B1"
    )

    # --------------------------------------------------
    # 2. MEMBUAT 2 ANGGOTA
    # --------------------------------------------------

    anggota1 = Anggota("A001", "Budi", 2)
    anggota2 = Anggota("A002", "Siti", 2)

    # --------------------------------------------------
    # 3. MENAMPILKAN INFORMASI AWAL BUKU
    # --------------------------------------------------

    print("=" * 55)
    print("PERPUSTAKAAN NYA ARYAAKS GAMING SKUY")
    print("=" * 55)

    print("Nama:", perpustakaan.nama)

    perpustakaan.tampilkan_buku()

    # --------------------------------------------------
    # 4. MENAMPILKAN INFORMASI ANGGOTA
    # --------------------------------------------------

    print("\n" + "=" * 55)
    print("              DATA ANGGOTA")
    print("=" * 55)

    print("\nAnggota 1")
    anggota1.info_anggota()

    print("\nAnggota 2")
    anggota2.info_anggota()

    # --------------------------------------------------
    # 5. PROSES PEMINJAMAN BUKU
    # --------------------------------------------------

    print("\n" + "=" * 55)
    print("              PROSES PEMINJAMAN")
    print("=" * 55)

    # Anggota 1 meminjam 2 buku
    anggota1.pinjam_buku(buku1)
    anggota1.pinjam_buku(buku2)

    # Anggota 2 meminjam 1 buku
    anggota2.pinjam_buku(buku3)

    # --------------------------------------------------
    # 6. MENAMPILKAN DAFTAR PEMINJAMAN
    # --------------------------------------------------

    print("\n" + "=" * 55)
    print("           DAFTAR PEMINJAMAN ANGGOTA")
    print("=" * 55)

    anggota1.tampilkan_peminjaman()
    anggota2.tampilkan_peminjaman()

    # --------------------------------------------------
    # 7. PROSES PENGEMBALIAN BUKU
    # --------------------------------------------------

    print("\n" + "=" * 55)
    print("              PENGEMBALIAN BUKU")
    print("=" * 55)

    # Budi mengembalikan buku B002
    anggota1.kembalikan_buku("B002")

    # --------------------------------------------------
    # 8. DAFTAR PEMINJAMAN SETELAH PENGEMBALIAN
    # --------------------------------------------------

    print("\n" + "=" * 55)
    print("       STATUS PEMINJAMAN SETELAH PENGEMBALIAN")
    print("=" * 55)

    anggota1.tampilkan_peminjaman()
    anggota2.tampilkan_peminjaman()

    # --------------------------------------------------
    # 9. INFORMASI STOK BUKU TERBARU
    # --------------------------------------------------

    print("\n" + "=" * 55)
    print("             STOK BUKU TERBARU")
    print("=" * 55)

    perpustakaan.tampilkan_buku()

    print("\n" + "=" * 55)
    print("               PROGRAM SELESAI")
    print("=" * 55)
