# Soal 4 (Menengah)
# Sistem Pencarian Produk Menggunakan Hash Table

# Sebuah toko memiliki data produk:

# Kode    Nama
# 101     Laptop
# 102     Mouse
# 103     Keyboard
# 104     Monitor
# 105     Printer
# 106     Speaker
# 107     Flashdisk
# 108     Webcam

# Buatlah program yang:

# Menyimpan data menggunakan Hash Table.
# Menggunakan fungsi hash:
# Hash(key)=keymod7
# Collision menggunakan Separate Chaining (Linked List).
# Memungkinkan pengguna mencari produk berdasarkan kode.

# Contoh

# Input

# 107

# Output

# Produk ditemukan

# Kode : 107
# Nama : Flashdisk

# Jika tidak ditemukan

# Produk tidak ditemukan.

# Kompetensi
# Separate Chaining
# Hash Table dengan objek
# Searching O(1)


# ==========================================
# Class Product
# ==========================================

class Product:

    def __init__(self, code, name):

        self.code = code
        self.name = name

    def __str__(self):

        return f"Kode : {self.code} | Nama : {self.name}"


# ==========================================
# Class HashTable
# ==========================================

class HashTable:

    def __init__(self, size):

        self.size = size

        # setiap index berupa list kosong
        self.table = [[] for _ in range(size)]

    # fungsi hash

    def hash_function(self, key):

        return key % self.size

    # insert

    def insert(self, product):

        index = self.hash_function(product.code)

        self.table[index].append(product)

    # search

    def search(self, code):

        index = self.hash_function(code)

        bucket = self.table[index]

        for product in bucket:

            if product.code == code:

                return product

        return None

    # display

    def display(self):

        print("\nIsi Hash Table")

        print("--------------------------------")

        for i in range(self.size):

            print(f"Index {i} :", end=" ")

            if len(self.table[i]) == 0:

                print("Empty")

            else:

                for product in self.table[i]:

                    print(f"[{product.code}-{product.name}]", end=" ")

                print()


# ==========================================
# Program Utama
# ==========================================

hash_table = HashTable(7)

data_produk = [

    Product(101, "Laptop"),
    Product(102, "Mouse"),
    Product(103, "Keyboard"),
    Product(104, "Monitor"),
    Product(105, "Printer"),
    Product(106, "Speaker"),
    Product(107, "Flashdisk"),
    Product(108, "Webcam")

]

for produk in data_produk:

    hash_table.insert(produk)

hash_table.display()

print()

kode = int(input("Masukkan kode produk : "))

hasil = hash_table.search(kode)

if hasil:

    print("\nProduk ditemukan")

    print("---------------------")

    print("Kode :", hasil.code)

    print("Nama :", hasil.name)

else:

    print("\nProduk tidak ditemukan.")

# jawaban/output:

# Isi Hash Table
# --------------------------------
# Index 0 : [105-Printer] 
# Index 1 : [106-Speaker] 
# Index 2 : [107-Flashdisk] 
# Index 3 : [101-Laptop] [108-Webcam] 
# Index 4 : [102-Mouse] 
# Index 5 : [103-Keyboard] 
# Index 6 : [104-Monitor] 

# Masukkan kode produk : 105

# Produk ditemukan


# Isi Hash Table
# --------------------------------
# Index 0 : [105-Printer] 
# Index 1 : [106-Speaker] 
# Index 2 : [107-Flashdisk] 
# Index 3 : [101-Laptop] [108-Webcam] 
# Index 4 : [102-Mouse] 
# Index 5 : [103-Keyboard] 
# Index 6 : [104-Monitor]

# Masukkan kode produk : 100

# Produk tidak ditemukan.