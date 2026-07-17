def mod(number, cellNumber):  # Mendefinisikan fungsi untuk menghitung nilai modulo
    return number % cellNumber  # Mengembalikan sisa hasil pembagian number oleh cellNumber

print(mod(400, 24))  # Menjalankan fungsi mod dan mencetak hasilnya ke layar

def modASCII(string, cellNumber):  # Fungsi untuk membuat hash sederhana dari sebuah string
    total = 0  # Variabel penampung jumlah nilai ASCII
    for i in string:  # Melakukan perulangan pada setiap karakter dalam string
        total += ord(i)  # Mengubah karakter menjadi ASCII lalu menambahkannya ke total
    return total % cellNumber  # Mengembalikan hasil modulo dari total ASCII

print(modASCII("ABC", 24))  # Menghitung hash string "ABC" dan menampilkan hasilnya

# jawaban/output:
# 16
# 6