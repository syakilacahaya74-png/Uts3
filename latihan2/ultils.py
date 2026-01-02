def hitung_rata_rata(data):

if not data:

return 0

return sum(data) / len(data)

def parse(data_str):

return [int(angka) for angka in data_str.split()]
