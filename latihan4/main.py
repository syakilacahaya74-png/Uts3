from utils import kalkulasi_total, ubah_ke_list, cek_potongan

data_input = input("Masukkan data harga: ")
data = ubah_ke_list(data_input)

total = kalkulasi_total(data)
potongan = cek_potongan(total)
jumlah_bayar = total - potongan

print("Total harga:", total)
print("Potongan harga:", potongan)
print("Jumlah yang dibayar:", jumlah_bayar)