print("===================================")
print("        PROGRAM KASIR TOKO")
print("===================================")

daftar_barang = {
    1: ["Buku Tulis", 5000],
    2: ["Pulpen", 3000],
    3: ["Pensil", 2000],
    4: ["Penghapus", 1500],
    5: ["Penggaris", 4000]
}

total_belanja = 0
keranjang = []

print("\nDAFTAR BARANG")
for kode, barang in daftar_barang.items():
    print(f"{kode}. {barang[0]} - Rp{barang[1]}")

while True:
    print("\n-------------------------------")
    kode = int(input("Masukkan kode barang (0 untuk selesai): "))

    if kode == 0:
        break

    if kode in daftar_barang:
        nama = daftar_barang[kode][0]
        harga = daftar_barang[kode][1]

        jumlah = int(input("Masukkan jumlah barang: "))

        subtotal = harga * jumlah
        total_belanja += subtotal

        keranjang.append([nama, harga, jumlah, subtotal])

        print("Barang berhasil ditambahkan!")
        print("Subtotal: Rp", subtotal)

    else:
        print("Kode barang tidak ditemukan!")

print("\n===================================")
print("           STRUK BELANJA")
print("===================================")

for barang in keranjang:
    print("Nama Barang :", barang[0])
    print("Harga       : Rp", barang[1])
    print("Jumlah      :", barang[2])
    print("Subtotal    : Rp", barang[3])
    print("-------------------------------")

print("Total Belanja : Rp", total_belanja)

if total_belanja > 0:
    bayar = int(input("\nMasukkan uang pembayaran: Rp"))

    while bayar < total_belanja:
        print("Uang pembayaran kurang!")
        bayar = int(input("Masukkan uang kembali: Rp"))

    kembalian = bayar - total_belanja

    print("\n===================================")
    print("          PEMBAYARAN")
    print("===================================")
    print("Total Belanja : Rp", total_belanja)
    print("Uang Bayar    : Rp", bayar)
    print("Kembalian     : Rp", kembalian)
    print("===================================")
    print("    TERIMA KASIH TELAH BELANJA")
    print("===================================")

else:
    print("Tidak ada barang yang dibeli.")