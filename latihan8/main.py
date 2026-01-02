jumlah_konsumen = int(input("Masukkan Jumlah Konsumen: "))

for i in range(1, jumlah_konsumen + 1):

harga_input = input(f"Masukkan Harga Barang yang dibeli Konsumen {i}: ")

harga_list =

parse_harga(harga_input)

total hitung_total(harga_list)

print(f"Total Pembayaran Konsumen {i}: {total}")