def format_persen(nilai):

    Mengubah angka desimal menjadi format persen.
    Contoh: 0.25 → '25%'

    return f"{nilai * 100:.0f}%"