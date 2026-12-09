MAKS_BUKU = 100

DDC = [
    "Karya Umum",                          
    "Filsafat dan Psikologi",              
    "Agama",                               
    "Ilmu Politik & Ekonomi",              
    "Bahasa",                              
    "Ilmu Pengetahuan Alam & Matematika",   
    "Teknologi & Ilmu Terapan",             
    "Seni, Hiburan & Olahraga",             
    "Kesusasteraan",                       
    "Sejarah & Geografi"                   
]

NAMA_BULAN = [
    "", "Januari", "Februari", "Maret", "April", "Mei", "Juni",
    "Juli", "Agustus", "September", "Oktober", "November", "Desember"
]

kode_buku = [""] * MAKS_BUKU
nama_buku = [""] * MAKS_BUKU
jenis_buku = [""] * MAKS_BUKU
stok_buku = [0] * MAKS_BUKU
n_buku = 0

def kode_valid(kode):
    """Memeriksa kode buku harus terdiri dari tepat 3 digit."""
    return len(kode) == 3 and kode.isdigit()


def input_stok():
    """Meminta stok berupa bilangan bulat yang tidak negatif."""
    while True:
        teks = input("Stok buku      : ").strip()

        try:
            stok = int(teks)
        except ValueError:
            print("  >> Stok harus berupa angka. Silakan ulangi.")
            continue

        if stok >= 0:
            return stok

        print("  >> Stok tidak boleh negatif. Silakan ulangi.")

def input_nama_buku():
    """Meminta nama buku sampai tidak kosong."""
    while True:
        nama = input("Nama buku      : ").strip()

        if nama:
            return nama

        print("  >> Nama buku tidak boleh kosong.")

def jenis_ddc(kode):
    """Menentukan jenis buku berdasarkan digit pertama kode."""
    return DDC[int(kode[0])]

def input_data():
    """Mengisi data buku sampai pengguna mengetik stop atau array penuh."""
    global n_buku

    print()
    print("------------- INPUT DATA BUKU -------------")
    print("Panduan kode DDC:")
    for i in range(len(DDC)):
        print(f"  {i}00 - {DDC[i]}")
    print("Ketik 'stop' pada isian kode untuk mengakhiri input.")
    print("-------------------------------------------")

    kode = input("Kode buku (3 digit) : ").strip()

    while kode.lower() != "stop" and n_buku < MAKS_BUKU:
        if kode_valid(kode):
            jenis = jenis_ddc(kode)
            nama = input_nama_buku()

            print(f"Jenis buku (DDC {kode[0]}00): {jenis}")
            stok = input_stok()

            kode_buku[n_buku] = kode
            nama_buku[n_buku] = nama
            jenis_buku[n_buku] = jenis
            stok_buku[n_buku] = stok

            n_buku += 1
            print(f"  >> Buku ke-{n_buku} tersimpan.")
        else:
            print("  >> Kode buku harus 3 digit angka (000-999).")

        if n_buku < MAKS_BUKU:
            kode = input("Kode buku (3 digit) : ").strip()

    if n_buku >= MAKS_BUKU:
        print(f"  >> Kapasitas maksimum {MAKS_BUKU} buku sudah tercapai.")

    print(f"  >> Total data tersimpan: {n_buku} buku.")

def tampil_data(bulan, tahun):
    """Menampilkan seluruh data buku."""
    print()
    print("=" * 100)
    print("DAFTAR BUKU".center(100))
    print(f"Bulan: {NAMA_BULAN[bulan]}    Tahun: {tahun}".center(100))
    print("=" * 100)

    if n_buku == 0:
        print("Data buku masih kosong.")
        print("=" * 100)
        return

    garis = "+" + "-" * 5 + "+" + "-" * 12 + "+" + "-" * 28 + "+" + "-" * 38 + "+" + "-" * 7 + "+"
    print(garis)
    print(f"| {'No':>3} | {'Kode Buku':<10} | {'Nama Buku':<26} | {'Jenis Buku':<36} | {'Stok':>5} |")
    print(garis)

    for i in range(n_buku):
        print(
            f"| {i + 1:>3} | {kode_buku[i]:<10} | "
            f"{nama_buku[i][:26]:<26} | "
            f"{jenis_buku[i][:36]:<36} | "
            f"{stok_buku[i]:>5} |"
        )

    print(garis)
    print(f"Jumlah data: {n_buku} buku".center(100))
    print("=" * 100)

def tukar_buku(m, k):
    """Menukar dua data buku pada seluruh array paralel."""
    kode_buku[m], kode_buku[k] = kode_buku[k], kode_buku[m]
    nama_buku[m], nama_buku[k] = nama_buku[k], nama_buku[m]
    jenis_buku[m], jenis_buku[k] = jenis_buku[k], jenis_buku[m]
    stok_buku[m], stok_buku[k] = stok_buku[k], stok_buku[m]

def bubble_sort_kode_asc():
    """Mengurutkan kode buku secara ascending menggunakan Bubble Sort."""
    n = n_buku

    for i in range(n - 1):
        for j in range(n - 1, i, -1):
            if kode_buku[j] < kode_buku[j - 1]:
                tukar_buku(j, j - 1)

def bubble_sort_nama_dsc():
    """Mengurutkan nama buku secara descending menggunakan Bubble Sort."""
    n = n_buku

    for i in range(n - 1):
        for j in range(n - 1, i, -1):
            if nama_buku[j] > nama_buku[j - 1]:
                tukar_buku(j, j - 1)

def max_sort_jenis_asc():
    """Mengurutkan jenis buku secara ascending menggunakan Maximum Sort."""
    n = n_buku

    for i in range(n - 1):
        imax = 0

        for j in range(1, n - i):
            if jenis_buku[j] > jenis_buku[imax]:
                imax = j

        tukar_buku(imax, n - 1 - i)

def max_sort_stok_dsc():
    """Mengurutkan stok buku secara descending menggunakan Maximum Sort."""
    n = n_buku

    for i in range(n - 1):
        imax = i

        for j in range(i + 1, n):
            if stok_buku[j] > stok_buku[imax]:
                imax = j

        tukar_buku(imax, i)

def tampil_menu():
    judul = "MENU PENGELOLAAN DATA BUKU"
    isi = [
        "  1. Input Data Buku",
        "  2. Tampilkan Data Buku",
        "  3. Urut Kode Buku  (Bubble Sort - Ascending)",
        "  4. Urut Nama Buku  (Bubble Sort - Descending)",
        "  5. Urut Jenis Buku (Maximum Sort - Ascending)",
        "  6. Urut Stok Buku  (Maximum Sort - Descending)",
        "  0. Keluar"
    ]

    lebar = max(len(judul), max(len(item) for item in isi)) + 4

    print()
    print("+" + "-" * lebar + "+")
    print(f"| {judul:^{lebar - 2}} |")
    print("+" + "-" * lebar + "+")

    for item in isi:
        print(f"| {item:<{lebar - 2}} |")

    print("+" + "-" * lebar + "+")


def baca_pilihan():
    teks = input("Pilih menu (0-6): ").strip()

    if teks.isdigit():
        return int(teks)

    return -1


def main():
    print()
    print("=" * 88)
    print("PROGRAM PENGOLAHAN DATA BUKU".center(88))
    print("=" * 88)

    while True:
        try:
            bulan = int(input("Bulan (1-12)     : ").strip())
        except ValueError:
            bulan = -1

        if 1 <= bulan <= 12:
            break

        print("  >> Bulan harus berupa angka 1 sampai 12.")

    while True:
        try:
            tahun = int(input("Tahun            : ").strip())
        except ValueError:
            tahun = -1

        if tahun > 0:
            break

        print("  >> Tahun harus berupa angka positif.")

    while True:
        tampil_menu()
        pilihan = baca_pilihan()

        if pilihan == 1:
            input_data()

        elif pilihan == 2:
            tampil_data(bulan, tahun)

        elif pilihan == 3:
            bubble_sort_kode_asc()
            print("\n>> Data diurutkan berdasarkan KODE BUKU (Bubble Sort - Ascending).")
            tampil_data(bulan, tahun)

        elif pilihan == 4:
            bubble_sort_nama_dsc()
            print("\n>> Data diurutkan berdasarkan NAMA BUKU (Bubble Sort - Descending).")
            tampil_data(bulan, tahun)

        elif pilihan == 5:
            max_sort_jenis_asc()
            print("\n>> Data diurutkan berdasarkan JENIS BUKU (Maximum Sort - Ascending).")
            tampil_data(bulan, tahun)

        elif pilihan == 6:
            max_sort_stok_dsc()
            print("\n>> Data diurutkan berdasarkan STOK BUKU (Maximum Sort - Descending).")
            tampil_data(bulan, tahun)

        elif pilihan == 0:
            print("\nTerima kasih. Program selesai.")
            break

        else:
            print("\n>> Pilihan tidak dikenal. Silakan masukkan angka 0-6.")


if __name__ == "__main__":
    main()
