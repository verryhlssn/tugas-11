# Soal 1 (Mudah)
# Implementasi Hash Table Sederhana

# Buatlah sebuah program yang mengimplementasikan Hash Table menggunakan array dengan metode Modulo Hash Function.

# Spesifikasi
# Ukuran Hash Table = 10
# Hash Function:
# Hash(key)=keymod10
# Jika terjadi collision, gunakan Linear Probing.

# Input
# 25
# 36
# 47
# 58
# 69
# 80

# Output yang Diharapkan
# Index 0 : 80
# Index 1 : Empty
# Index 2 : Empty
# Index 3 : Empty
# Index 4 : Empty
# Index 5 : 25
# Index 6 : 36
# Index 7 : 47
# Index 8 : 58
# Index 9 : 69

# Kompetensi
# Memahami Hash Function
# Memahami Collision Handling
# Mengimplementasikan Linear Probing

class HashTable:
    def __init__(self, size):
        self.size = size
        self.table = [None] * size

    # Fungsi Hash
    def hash_function(self, key):
        return key % self.size

    # Insert dengan Linear Probing
    def insert(self, key):
        index = self.hash_function(key)

        while self.table[index] is not None:
            index = (index + 1) % self.size

        self.table[index] = key

    # Menampilkan isi Hash Table
    def display(self):
        print("\nIsi Hash Table")
        print("-" * 30)

        for i in range(self.size):
            if self.table[i] is None:
                print(f"Index {i} : Empty")
            else:
                print(f"Index {i} : {self.table[i]}")


# ===========================
# Program Utama
# ===========================

hash_table = HashTable(10)

data = [25, 36, 47, 58, 69, 80]

for item in data:
    hash_table.insert(item)

hash_table.display()

# jawaban/output:

# Index 0 : 80
# Index 1 : Empty
# Index 2 : Empty
# Index 3 : Empty
# Index 4 : Empty
# Index 5 : 25
# Index 6 : 36
# Index 7 : 47
# Index 8 : 58
# Index 9 : 69