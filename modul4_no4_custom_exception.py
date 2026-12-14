class UmurTidakValidError(Exception):
    """Kesalahan untuk umur yang tidak masuk akal."""
    pass


# Latihan b
class UmurTerlaluMudaError(Exception):
    """Dilempar jika umur < 5."""
    pass


# Latihan c
class UmurTerlaluTuaError(Exception):
    """Dilempar jika umur > 100."""
    pass


# Latihan e
class AkunTidakDiizinkanError(Exception):
    """Dilempar jika umur < 18 saat mendaftar akun."""
    pass


def set_umur(umur):
    if umur < 0:
        raise UmurTidakValidError("Umur tidak boleh negatif!")
    if umur < 5:
        raise UmurTerlaluMudaError("Umur terlalu muda, minimal 5 tahun.")
    if umur > 100:
        raise UmurTerlaluTuaError("Umur terlalu tua, maksimal 100 tahun.")
    return umur


def daftar_akun(umur):
    if umur < 18:
        raise AkunTidakDiizinkanError("Akun tidak diizinkan, umur minimal 18 tahun.")
    return "Akun berhasil didaftarkan!"


if __name__ == "__main__":
    # Latihan d: ulangi input sampai valid
    while True:
        try:
            u = int(input("Masukkan umur: "))
            umur = set_umur(u)
        except ValueError:
            print("Input harus berupa bilangan bulat!")
        except UmurTidakValidError as e:
            print(e)
        except UmurTerlaluMudaError as e:
            print(e)
        except UmurTerlaluTuaError as e:
            print(e)
        else:
            print("Umur berhasil disimpan:", umur)
            break

    # Latihan e: pendaftaran akun
    try:
        print(daftar_akun(umur))
    except AkunTidakDiizinkanError as e:
        print("Gagal daftar:", e)