def parse_harga (harga_str):

return [int(h) for h in

harga_str.split()]

def hitung_total(harga_list):

return sum(harga_list)