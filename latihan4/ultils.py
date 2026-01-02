def kalkulasi_total(data_list):
    Menghitung total dari list angka.
    return sum(data_list)

def cek_potongan(total):
    Menghitung diskon berdasarkan total harga.
    Diskon 10% jika total lebih dari 100000, jika tidak maka 0.

    if total> 100000:
        return total * 0.10
    return 0