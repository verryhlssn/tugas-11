# Soal 2 (Mudah-Menengah)
# Mengurutkan Data Mahasiswa Menggunakan Quick Sort

# Sebuah kelas memiliki daftar nilai mahasiswa sebagai berikut:

# 78, 65, 90, 88, 55, 72, 95, 60, 84, 70

# Buatlah program menggunakan algoritma Quick Sort untuk mengurutkan nilai tersebut dari kecil ke besar.

# Output
# 55
# 60
# 65
# 70
# 72
# 78
# 84
# 88
# 90
# 95

# Tambahan

# Hitung juga:

# Jumlah elemen
# Nilai minimum
# Nilai maksimum
# Nilai rata-rata

# Kompetensi
# Rekursi
# Divide and Conquer
# Analisis kompleksitas Quick Sort

# ==================================
# Fungsi Quick Sort
# ==================================

def quick_sort(data):

    if len(data) <= 1:
        return data

    # memilih pivot (elemen tengah)
    pivot = data[len(data) // 2]

    left = []
    middle = []
    right = []

    for item in data:

        if item < pivot:
            left.append(item)

        elif item == pivot:
            middle.append(item)

        else:
            right.append(item)

    return quick_sort(left) + middle + quick_sort(right)


# ==================================
# Program Utama
# ==================================

nilai = [78, 65, 90, 88, 55, 72, 95, 60, 84, 70]

print("Data Awal")
print(nilai)

hasil = quick_sort(nilai)

print("\nData Setelah Quick Sort")
print(hasil)

jumlah_data = len(hasil)
nilai_min = min(hasil)
nilai_max = max(hasil)
rata_rata = sum(hasil) / jumlah_data

print("\nStatistik Data")
print("----------------------")
print("Jumlah Data :", jumlah_data)
print("Nilai Minimum :", nilai_min)
print("Nilai Maksimum :", nilai_max)
print("Nilai Rata-rata :", round(rata_rata, 2))

# jawaban/output:

# Data Awal
# [78, 65, 90, 88, 55, 72, 95, 60, 84, 70]

# Data Setelah Quick Sort
# [55, 60, 65, 70, 72, 78, 84, 88, 90, 95]

# Statistik Data
# ----------------------
# Jumlah Data : 10
# Nilai Minimum : 55
# Nilai Maksimum : 95
# Nilai Rata-rata : 75.7