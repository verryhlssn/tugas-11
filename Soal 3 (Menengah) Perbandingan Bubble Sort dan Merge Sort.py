# Soal 3 (Menengah)
# Perbandingan Bubble Sort dan Merge Sort

# Buatlah dua buah fungsi:

# bubbleSort()
# mergeSort()

# Kemudian lakukan pengurutan terhadap data:

# 54, 23, 87, 12, 65, 34, 98, 41, 19, 76

# Program harus menampilkan

# Hasil Bubble Sort
# Hasil Merge Sort
# Jumlah perbandingan (comparison)
# Jumlah pertukaran (swap)
# Waktu eksekusi masing-masing algoritma

# Contoh Output

# Bubble Sort
# --------------
# Data : 12 19 23 34 41 54 65 76 87 98
# Comparison : xxx
# Swap : xxx
# Execution Time : xxx ms

# Merge Sort
# --------------
# Data : 12 19 23 34 41 54 65 76 87 98
# Comparison : xxx
# Swap : xxx
# Execution Time : xxx ms

# Kompetensi

# Analisis efisiensi algoritma
# Time Complexity
# Implementasi Merge Sort


import time

# ==========================================
# Bubble Sort
# ==========================================

def bubble_sort(data):

    arr = data.copy()

    comparison = 0
    swap = 0

    n = len(arr)

    for i in range(n):

        for j in range(0, n - i - 1):

            comparison += 1

            if arr[j] > arr[j + 1]:

                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swap += 1

    return arr, comparison, swap


# ==========================================
# Merge Sort
# ==========================================

comparison_merge = 0
swap_merge = 0

def merge_sort(arr):

    global comparison_merge
    global swap_merge

    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2

    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)


def merge(left, right):

    global comparison_merge
    global swap_merge

    result = []

    i = 0
    j = 0

    while i < len(left) and j < len(right):

        comparison_merge += 1

        if left[i] < right[j]:

            result.append(left[i])
            i += 1

        else:

            result.append(right[j])
            j += 1

        swap_merge += 1

    while i < len(left):

        result.append(left[i])
        i += 1

    while j < len(right):

        result.append(right[j])
        j += 1

    return result


# ==========================================
# Program Utama
# ==========================================

data = [54, 23, 87, 12, 65, 34, 98, 41, 19, 76]

print("Data Awal")
print(data)

# Bubble Sort

start = time.perf_counter()

bubble_result, bubble_compare, bubble_swap = bubble_sort(data)

bubble_time = (time.perf_counter() - start) * 1000


# Merge Sort

start = time.perf_counter()

merge_result = merge_sort(data.copy())

merge_time = (time.perf_counter() - start) * 1000


# ==========================================
# Output
# ==========================================

print("\n==============================")
print("BUBBLE SORT")
print("==============================")

print("Data :", bubble_result)
print("Comparison :", bubble_compare)
print("Swap :", bubble_swap)
print("Execution Time : %.5f ms" % bubble_time)

print("\n==============================")
print("MERGE SORT")
print("==============================")

print("Data :", merge_result)
print("Comparison :", comparison_merge)
print("Swap :", swap_merge)
print("Execution Time : %.5f ms" % merge_time)

# jawaban/output:

# Data Awal
# [54, 23, 87, 12, 65, 34, 98, 41, 19, 76]

# ==============================
# BUBBLE SORT
# ==============================
# Data : [12, 19, 23, 34, 41, 54, 65, 76, 87, 98]
# Comparison : 45
# Swap : 21
# Execution Time : 0.02380 ms

# ==============================
# MERGE SORT
# ==============================
# Data : [12, 19, 23, 34, 41, 54, 65, 76, 87, 98]
# Comparison : 24
# Swap : 24
# Execution Time : 0.02820 ms