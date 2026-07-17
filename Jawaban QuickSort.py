def swap(my_list, index1, index2):  # Fungsi untuk menukar posisi dua elemen dalam list
    my_list[index1], my_list[index2] = my_list[index2], my_list[index1]  # Menukar nilai menggunakan tuple unpacking


def pivot(my_list, pivot_index, end_index):  # Menentukan posisi pivot yang benar
    swap_index = pivot_index  # Menyimpan posisi terakhir elemen yang lebih kecil dari pivot
    for i in range(pivot_index + 1, end_index + 1):  # Memeriksa semua elemen setelah pivot
        if my_list[i] < my_list[pivot_index]:  # Jika elemen lebih kecil dari pivot
            swap_index += 1  # Geser batas area elemen yang lebih kecil
            swap(my_list, swap_index, i)  # Tukar elemen ke area kiri pivot
    swap(my_list, pivot_index, swap_index)  # Pindahkan pivot ke posisi akhirnya
    return swap_index  # Mengembalikan indeks pivot yang baru


def quicksort_helper(my_list, left, right):  # Fungsi rekursif untuk mengurutkan sebagian list
    if left < right:  # Hanya diproses jika masih ada lebih dari satu elemen
        pivot_index = pivot(my_list, left, right)  # Menentukan posisi pivot
        quicksort_helper(my_list, left, pivot_index - 1)  # Mengurutkan bagian kiri pivot
        quicksort_helper(my_list, pivot_index + 1, right)  # Mengurutkan bagian kanan pivot
    return my_list  # Mengembalikan list yang sudah diurutkan


def quicksort(my_list):  # Fungsi utama Quick Sort yang dipanggil pengguna
    return quicksort_helper(my_list, 0, len(my_list) - 1)  # Mengurutkan dari indeks awal hingga akhir


my_list = [3, 5, 0, 6, 2, 1, 4]  # Data yang akan diurutkan
print(quicksort(my_list))  # Menampilkan hasil pengurutan ke layar

# jawaban/output:
# [0, 1, 2, 3, 4, 5, 6]