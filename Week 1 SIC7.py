nama_produk_1 = "Kopi Pagi"
harga_produk_1 = float(18000.5)
nama_produk_2 = "Roti Cokelat"
harga_produk_2 = int(10000)
status_ketersediaan_roti = bool(1)

print("Nama Produk 1:", nama_produk_1)
print("Harga Produk 1:", harga_produk_1)
print("Nama Produk 2:", nama_produk_2)
print("Harga Produk 2:", harga_produk_2)
print("Status Ketersediaan Roti: ", status_ketersediaan_roti)

# Konversi Tipe Data dan Input Pengguna
jumlah_kopi_str = (input("Jumlah pesanan kopi: "))
jumlah_roti_str = (input("Jumlah pesanan roti: "))

# Ubah Tipe Data Ke Int
jumlah_kopi_int = int(jumlah_kopi_str)
jumlah_roti_int = int(jumlah_roti_str)
print("Tipe Data Awal Jumlah Kopi:", type(jumlah_kopi_str))
print("Tipe Data Awal Jumlah Roti:", type(jumlah_roti_str))
print("Jumlah Kopi Setelah Konversi:", type(jumlah_kopi_int))
print("Jumlah Roti Setelah Konversi:", type(jumlah_roti_int))

# Operasi Pada Angka
total_harga_kopi = harga_produk_1 * jumlah_kopi_int
total_harga_roti = harga_produk_2 * jumlah_roti_int 
total_harga = total_harga_kopi + total_harga_roti
uang_bayar = int(50000)
kembalian = uang_bayar - total_harga
print("Total Harga Kopi:", total_harga_kopi)
print("Total Harga Roti:", total_harga_roti)
print("Total Belanja Keseluruhan:", total_harga)
print("Uang Kembalian:", kembalian)

# Operasi Pada String
nama_pelanggan = input("Masukan Nama Pelanggan: ")
pesan_terima_kasih = "Terima kasih, " + nama_pelanggan + " sudah berberlanja Coffee Shop Bahagia"
garis_pemisah = "*" * 25
print(garis_pemisah)
print(pesan_terima_kasih)
print(garis_pemisah)
print(f"Total harga Kopi Pagi Adalah Rp.{total_harga_kopi}-")