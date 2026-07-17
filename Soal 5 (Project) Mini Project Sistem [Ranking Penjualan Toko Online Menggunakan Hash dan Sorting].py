# Soal 5 (Project)
# Mini Project: Sistem Ranking Penjualan Toko Online Menggunakan Hash dan Sorting

# Latar Belakang

# Sebuah toko online ingin membuat sistem yang mampu:

# Menyimpan data produk secara cepat.
# Mencari produk berdasarkan ID.
# Menampilkan ranking produk berdasarkan jumlah penjualan.

# Mahasiswa diminta membuat aplikasi sederhana menggunakan kombinasi Hash Table dan Sorting Algorithm.

# Fitur yang Harus Dibuat

# 1. Menu Utama

# ==========================
# ONLINE STORE MANAGEMENT
# ==========================

# 1. Tambah Produk
# 2. Cari Produk
# 3. Tampilkan Semua Produk
# 4. Ranking Penjualan
# 5. Update Penjualan
# 6. Keluar

# 2. Struktur Data Produk

# ID Produk
# Nama Produk
# Kategori
# Harga
# Jumlah Penjualan

# Contoh

# ID    Nama       Kategori     Harga      Terjual
# 101   Laptop     Elektronik   8000000    120
# 102   Mouse      Aksesoris    150000     450
# 103   Keyboard   Aksesoris    300000     350

# 3. Implementasi Hash

# Gunakan:

# Hash(ID) = ID % 11

# Collision dapat menggunakan:

# Linear Probing, atau
# Separate Chaining.

# 4. Implementasi Sorting

# Menu Ranking harus dapat mengurutkan berdasarkan:

# Jumlah Penjualan (Descending)
# Harga (Ascending)
# Nama Produk (Alphabetical)

# Mahasiswa bebas memilih algoritma:

# Quick Sort
# Merge Sort
# Heap Sort

# 5. Fitur Pencarian

# Pengguna memasukkan ID:

# Masukkan ID Produk :
# 103

# Output

# ==========================
# DATA PRODUK
# ==========================

# ID          : 103
# Nama        : Keyboard
# Kategori    : Aksesoris
# Harga       : Rp300.000
# Terjual     : 350 unit


# ==========================================
# CLASS PRODUCT
# ==========================================

class Product:

    def __init__(self, id_produk, nama, kategori, harga, terjual):

        self.id = id_produk
        self.nama = nama
        self.kategori = kategori
        self.harga = harga
        self.terjual = terjual

    def tampil(self):

        print("-------------------------------")
        print("ID        :", self.id)
        print("Nama      :", self.nama)
        print("Kategori  :", self.kategori)
        print("Harga     :", self.harga)
        print("Terjual   :", self.terjual)
        print("-------------------------------")


# ==========================================
# CLASS HASH TABLE
# ==========================================

class HashTable:

    def __init__(self, size):

        self.size = size
        self.table = [None] * size

    def hash_function(self, key):

        return key % self.size

    def insert(self, product):

        index = self.hash_function(product.id)

        while self.table[index] is not None:

            index = (index + 1) % self.size

        self.table[index] = product

    def search(self, id_produk):

        index = self.hash_function(id_produk)

        start = index

        while self.table[index] is not None:

            if self.table[index].id == id_produk:

                return self.table[index]

            index = (index + 1) % self.size

            if index == start:

                break

        return None

    def get_all_products(self):

        data = []

        for item in self.table:

            if item is not None:

                data.append(item)

        return data


# ==========================================
# QUICK SORT
# ==========================================

def quick_sort(data, key):

    if len(data) <= 1:

        return data

    pivot = getattr(data[len(data)//2], key)

    left = []
    middle = []
    right = []

    for item in data:

        nilai = getattr(item, key)

        if nilai > pivot:

            left.append(item)

        elif nilai == pivot:

            middle.append(item)

        else:

            right.append(item)

    return quick_sort(left, key) + middle + quick_sort(right, key)


# ==========================================
# DATA AWAL
# ==========================================

hash_table = HashTable(11)

produk_awal = [

    Product(101, "Laptop", "Elektronik", 8000000, 120),
    Product(102, "Mouse", "Aksesoris", 150000, 450),
    Product(103, "Keyboard", "Aksesoris", 300000, 350),
    Product(104, "Monitor", "Elektronik", 2500000, 180),
    Product(105, "Printer", "Elektronik", 1800000, 90),
    Product(106, "Speaker", "Audio", 450000, 250)

]

for item in produk_awal:

    hash_table.insert(item)


# ==========================================
# MENU
# ==========================================

while True:

    print("\n=================================")
    print("ONLINE STORE MANAGEMENT")
    print("=================================")
    print("1. Tambah Produk")
    print("2. Cari Produk")
    print("3. Tampilkan Semua Produk")
    print("4. Ranking Penjualan")
    print("5. Update Penjualan")
    print("6. Statistik")
    print("7. Keluar")

    pilihan = input("Pilih menu : ")

    # ==================================

    if pilihan == "1":

        id_produk = int(input("ID Produk : "))
        nama = input("Nama Produk : ")
        kategori = input("Kategori : ")
        harga = int(input("Harga : "))
        terjual = int(input("Jumlah Terjual : "))

        baru = Product(id_produk, nama, kategori, harga, terjual)

        hash_table.insert(baru)

        print("Produk berhasil ditambahkan.")

    # ==================================

    elif pilihan == "2":

        cari = int(input("Masukkan ID Produk : "))

        hasil = hash_table.search(cari)

        if hasil:

            print("\nProduk ditemukan")

            hasil.tampil()

        else:

            print("Produk tidak ditemukan.")

    # ==================================

    elif pilihan == "3":

        semua = hash_table.get_all_products()

        print()

        for item in semua:

            item.tampil()

    # ==================================

    elif pilihan == "4":

        semua = hash_table.get_all_products()

        ranking = quick_sort(semua, "terjual")

        print("\n===== RANKING PENJUALAN =====\n")

        nomor = 1

        for item in ranking:

            print(
                nomor,
                item.nama,
                "-",
                item.terjual,
                "unit"
            )

            nomor += 1

    # ==================================

    elif pilihan == "5":

        cari = int(input("ID Produk : "))

        hasil = hash_table.search(cari)

        if hasil:

            tambahan = int(input("Tambahan Penjualan : "))

            hasil.terjual += tambahan

            print("Data berhasil diperbarui.")

        else:

            print("Produk tidak ditemukan.")

    # ==================================

    elif pilihan == "6":

        semua = hash_table.get_all_products()

        total_produk = len(semua)

        total_penjualan = 0

        produk_terlaris = semua[0]

        produk_termurah = semua[0]

        produk_termahal = semua[0]

        for item in semua:

            total_penjualan += item.terjual

            if item.terjual > produk_terlaris.terjual:

                produk_terlaris = item

            if item.harga < produk_termurah.harga:

                produk_termurah = item

            if item.harga > produk_termahal.harga:

                produk_termahal = item

        print("\n========== STATISTIK ==========")

        print("Total Produk :", total_produk)

        print("Total Penjualan :", total_penjualan)

        print("Produk Terlaris :", produk_terlaris.nama)

        print("Produk Termurah :", produk_termurah.nama)

        print("Produk Termahal :", produk_termahal.nama)

    # ==================================

    elif pilihan == "7":

        print("Program selesai.")

        break

    else:

        print("Pilihan tidak tersedia.")

# jawaban/output:

# =================================
# ONLINE STORE MANAGEMENT
# =================================
# 1. Tambah Produk
# 2. Cari Produk
# 3. Tampilkan Semua Produk
# 4. Ranking Penjualan
# 5. Update Penjualan
# 6. Statistik
# 7. Keluar
# Pilih menu : 1

# ID Produk : 107
# Nama Produk : Flashdisk
# Kategori : Aksesoris
# Harga : 200000
# Jumlah Terjual : 300
# Produk berhasil ditambahkan.

# =================================
# ONLINE STORE MANAGEMENT
# =================================
# 1. Tambah Produk
# 2. Cari Produk
# 3. Tampilkan Semua Produk
# 4. Ranking Penjualan
# 5. Update Penjualan
# 6. Statistik
# 7. Keluar
# Pilih menu : 2

# Masukkan ID Produk : 103
# Produk ditemukan
# -------------------------------
# ID        : 103
# Nama      : Keyboard
# Kategori  : Aksesoris
# Harga     : 300000
# Terjual   : 350

# =================================
# ONLINE STORE MANAGEMENT
# =================================
# 1. Tambah Produk
# 2. Cari Produk
# 3. Tampilkan Semua Produk
# 4. Ranking Penjualan
# 5. Update Penjualan
# 6. Statistik
# 7. Keluar
# Pilih menu : 3

# -------------------------------
# ID        : 101
# Nama      : Laptop
# Kategori  : Elektronik
# Harga     : 8000000
# Terjual   : 120
# -------------------------------
# ID        : 102
# Nama      : Mouse
# Kategori  : Aksesoris
# Harga     : 150000
# Terjual   : 450
# -------------------------------
# ID        : 103
# Nama      : Keyboard
# Kategori  : Aksesoris
# Harga     : 300000
# Terjual   : 350
# -------------------------------
# ID        : 104
# Nama      : Monitor
# Kategori  : Elektronik
# Harga     : 2500000
# Terjual   : 180
# -------------------------------
# ID        : 105
# Nama      : Printer
# Kategori  : Elektronik
# Harga     : 1800000
# Terjual   : 90
# -------------------------------
# ID        : 106
# Nama      : Speaker
# Kategori  : Audio
# Harga     : 450000
# Terjual   : 250
# -------------------------------
# ID        : 107
# Nama      : Flashdisk
# Kategori  : Aksesoris
# Harga     : 200000
# Terjual   : 300

# =================================
# ONLINE STORE MANAGEMENT
# =================================
# 1. Tambah Produk
# 2. Cari Produk
# 3. Tampilkan Semua Produk
# 4. Ranking Penjualan
# 5. Update Penjualan
# 6. Statistik
# 7. Keluar
# Pilih menu : 4

# ===== RANKING PENJUALAN =====
# 1 Laptop - 120 unit
# 2 Mouse - 450 unit
# 3 Keyboard - 350 unit
# 4 Monitor - 180 unit
# 5 Printer - 90 unit
# 6 Speaker - 250 unit
# 7 Flashdisk - 300 unit

# =================================
# ONLINE STORE MANAGEMENT
# =================================
# 1. Tambah Produk
# 2. Cari Produk
# 3. Tampilkan Semua Produk
# 4. Ranking Penjualan
# 5. Update Penjualan
# 6. Statistik
# 7. Keluar
# Pilih menu : 5

# ID Produk : 105
# Tambahan Penjualan : 30
# Data berhasil diperbarui.

# =================================
# ONLINE STORE MANAGEMENT
# =================================
# 1. Tambah Produk
# 2. Cari Produk
# 3. Tampilkan Semua Produk
# 4. Ranking Penjualan
# 5. Update Penjualan
# 6. Statistik
# 7. Keluar
# Pilih menu : 6

# ========== STATISTIK ==========
# Total Produk : 7
# Total Penjualan : 1540
# Produk Terlaris : Mouse
# Produk Termurah : Flashdisk
# Produk Termahal : Laptop

# =================================
# ONLINE STORE MANAGEMENT
# =================================
# 1. Tambah Produk
# 2. Cari Produk
# 3. Tampilkan Semua Produk
# 4. Ranking Penjualan
# 5. Update Penjualan
# 6. Statistik
# 7. Keluar
# Pilih menu : 7

# Program selesai.