
from os import system, name

line = "===================================="

# Fungsi membersihkan layar
def clear():
    if name == 'nt':
        system('cls')
    else:
        system('clear')


# Fungsi menampilkan menu
def tampilkan_menu():
    print(line)
    print("       PROGRAM DATA BUKU")
    print(line)
    print("1. Tampilkan Data Buku")
    print("2. Tambah Data Buku")
    print("3. Cari Data Buku")
    print("4. Edit Data Buku")
    print("5. Hapus Data Buku")
    print("6. Keluar")
    print(line)


# Fungsi membaca data buku
def baca_data():
    try:
        with open("databuku.txt", "r") as f:
            isi = f.readlines()
        return [x.strip() for x in isi if x.strip()]
    except FileNotFoundError:
        return []


# Fungsi menampilkan data buku
def show_data():
    clear()
    print(line)
    print("             DATA BUKU")
    print(line)

    isi = baca_data()

    if len(isi) == 0:
        print("Belum ada data buku.")
    else:
        print("{:<5} {:<30}".format("No", "Judul Buku"))
        print("------------------------------------")

        for i, buku in enumerate(isi, start=1):
            print("{:<5} {:<30}".format(i, buku))

    input("\nTekan Enter untuk kembali...")


# Fungsi menambahkan data buku
def insert_data():
    clear()
    print(line)
    print("          TAMBAH DATA BUKU")
    print(line)

    buku_baru = input("Masukkan Judul Buku: ")

    if buku_baru.strip() == "":
        print("Judul buku tidak boleh kosong.")
    else:
        with open("databuku.txt", "a") as f:
            f.write(buku_baru + "\n")

        print("Buku berhasil ditambahkan!")

    input("\nTekan Enter untuk kembali...")


# Fungsi mencari data buku
def search_data():
    clear()
    print(line)
    print("           CARI DATA BUKU")
    print(line)

    cari = input("Masukkan judul buku: ").lower()
    isi = baca_data()
    ditemukan = False

    for i, buku in enumerate(isi, start=1):
        if cari in buku.lower():
            print("\nBuku ditemukan!")
            print("Nomor       :", i)
            print("Judul Buku  :", buku)
            ditemukan = True

    if not ditemukan:
        print("Buku tidak ditemukan.")

    input("\nTekan Enter untuk kembali...")


# Fungsi mengedit data buku
def edit_data():
    clear()
    print(line)
    print("           EDIT DATA BUKU")
    print(line)

    isi = baca_data()
    judul_lama = input("Masukkan judul buku yang ingin diubah: ")

    if judul_lama not in isi:
        print("Buku tidak ditemukan.")
    else:
        judul_baru = input("Masukkan judul buku baru: ")

        if judul_baru.strip() == "":
            print("Judul baru tidak boleh kosong.")
        else:
            index = isi.index(judul_lama)
            isi[index] = judul_baru

            with open("databuku.txt", "w") as f:
                for buku in isi:
                    f.write(buku + "\n")

            print("Data buku berhasil diubah!")

    input("\nTekan Enter untuk kembali...")


# Fungsi menghapus data buku
def delete_data():
    clear()
    print(line)
    print("          HAPUS DATA BUKU")
    print(line)

    isi = baca_data()
    judul = input("Masukkan judul buku yang ingin dihapus: ")

    if judul in isi:
        isi.remove(judul)

        with open("databuku.txt", "w") as f:
            for buku in isi:
                f.write(buku + "\n")

        print("Data buku berhasil dihapus!")
    else:
        print("Buku tidak ditemukan.")

    input("\nTekan Enter untuk kembali...")


# Program utama
def main():
    while True:
        clear()
        tampilkan_menu()

        pilihan = input("Pilih menu (1-6): ")

        if pilihan == "1":
            show_data()
        elif pilihan == "2":
            insert_data()
        elif pilihan == "3":
            search_data()
        elif pilihan == "4":
            edit_data()
        elif pilihan == "5":
            delete_data()
        elif pilihan == "6":
            print("Terima kasih telah menggunakan program!")
            break
        else:
            print("Pilihan tidak valid!")
            input("Tekan Enter untuk mencoba lagi...")


# Menjalankan program
if __name__ == "__main__":
    main()
