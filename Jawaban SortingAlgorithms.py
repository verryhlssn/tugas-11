import math  # Mengimpor modul matematika untuk fungsi sqrt dan ceil


def bubbleSort(customList):  # Fungsi Bubble Sort
    for i in range(len(customList)-1):  # Mengatur jumlah putaran sorting
        for j in range(len(customList)-i-1):  # Membandingkan elemen yang bersebelahan
            if customList[j] > customList[j+1]:  # Jika urutan salah
                customList[j], customList[j+1] = customList[j+1], customList[j]  # Menukar posisi elemen
    print(customList)  # Menampilkan hasil sorting


def selectionSort(customList):  # Fungsi Selection Sort
    for i in range(len(customList)):  # Menentukan posisi yang akan diisi
        min_index = i  # Menganggap elemen saat ini adalah yang terkecil

        for j in range(i+1, len(customList)):  # Mencari elemen terkecil berikutnya
            if customList[min_index] > customList[j]:  # Jika ditemukan elemen lebih kecil
                min_index = j  # Menyimpan indeks elemen terkecil

        customList[i], customList[min_index] = customList[min_index], customList[i]  # Menukar posisi elemen
    print(customList)  # Menampilkan hasil sorting


def insertionSort(customList):  # Fungsi Insertion Sort
    for i in range(1, len(customList)):  # Mulai dari elemen kedua
        key = customList[i]  # Menyimpan nilai yang akan disisipkan
        j = i - 1  # Mulai membandingkan dari elemen sebelumnya

        while j >= 0 and key < customList[j]:  # Geser elemen yang lebih besar ke kanan
            customList[j+1] = customList[j]  # Menyalin elemen ke posisi berikutnya
            j -= 1  # Mundur ke elemen sebelumnya

        customList[j+1] = key  # Menempatkan key pada posisi yang benar

    return customList  # Mengembalikan hasil sorting


def bucketSort(customList):  # Fungsi Bucket Sort
    numberofBuckets = round(math.sqrt(len(customList)))  # Menentukan jumlah bucket
    maxValue = max(customList)  # Mencari nilai terbesar
    arr = []  # Menyimpan bucket

    for i in range(numberofBuckets):  # Membuat bucket kosong
        arr.append([])  # Menambahkan bucket ke dalam list

    for j in customList:  # Menempatkan data ke bucket yang sesuai
        index_b = math.ceil(j * numberofBuckets / maxValue)  # Menghitung indeks bucket
        arr[index_b - 1].append(j)  # Memasukkan data ke bucket yang sesuai

    for i in range(numberofBuckets):  # Mengurutkan isi setiap bucket
        arr[i] = insertionSort(arr[i])  # Mengurutkan bucket menggunakan Insertion Sort

    k = 0  # Indeks untuk menggabungkan kembali data

    for i in range(numberofBuckets):  # Menelusuri setiap bucket
        for j in range(len(arr[i])):  # Menelusuri setiap elemen dalam bucket
            customList[k] = arr[i][j]  # Menyalin elemen ke array utama
            k += 1  # Berpindah ke indeks berikutnya

    return customList  # Mengembalikan hasil sorting


def merge(customList, l, m, r):  # Menggabungkan dua bagian array yang sudah terurut
    n1 = m - l + 1  # Menghitung jumlah elemen pada bagian kiri
    n2 = r - m  # Menghitung jumlah elemen pada bagian kanan

    L = [0] * n1  # Membuat array sementara untuk bagian kiri
    R = [0] * n2  # Membuat array sementara untuk bagian kanan

    for i in range(n1):  # Menyalin data ke array kiri
        L[i] = customList[l + i]  # Mengisi array kiri dengan data dari array utama

    for j in range(n2):  # Menyalin data ke array kanan
        R[j] = customList[m + 1 + j]  # Mengisi array kanan dengan data dari array utama

    i = 0  # Indeks awal array kiri
    j = 0  # Indeks awal array kanan
    k = l  # Indeks awal pada array utama

    while i < n1 and j < n2:  # Membandingkan isi kedua array
        if L[i] <= R[j]:  # Jika elemen kiri lebih kecil atau sama
            customList[k] = L[i]  # Menyalin elemen kiri ke array utama
            i += 1  # Pindah ke elemen berikutnya di array kiri
        else:  # Jika elemen kanan lebih kecil
            customList[k] = R[j]  # Menyalin elemen kanan ke array utama
            j += 1  # Pindah ke elemen berikutnya di array kanan
        k += 1  # Pindah ke posisi berikutnya pada array utama

    while i < n1:  # Menyalin sisa array kiri
        customList[k] = L[i]  # Menyalin elemen yang tersisa dari array kiri
        i += 1  # Pindah ke elemen kiri berikutnya
        k += 1  # Pindah ke posisi berikutnya pada array utama

    while j < n2:  # Menyalin sisa array kanan
        customList[k] = R[j]  # Menyalin elemen yang tersisa dari array kanan
        j += 1  # Pindah ke elemen kanan berikutnya
        k += 1  # Pindah ke posisi berikutnya pada array utama


def mergeSort(customList, l, r):  # Fungsi rekursif Merge Sort
    if l < r:  # Memastikan masih ada data yang dapat dibagi
        m = (l + r) // 2  # Menentukan titik tengah array
        mergeSort(customList, l, m)  # Mengurutkan bagian kiri
        mergeSort(customList, m + 1, r)  # Mengurutkan bagian kanan
        merge(customList, l, m, r)  # Menggabungkan kedua bagian

    return customList  # Mengembalikan hasil sorting


def partition(customList, low, high):  # Membagi array berdasarkan pivot
    i = low - 1  # Menyimpan posisi elemen yang lebih kecil dari pivot
    pivot = customList[high]  # Menggunakan elemen terakhir sebagai pivot

    for j in range(low, high):  # Memeriksa setiap elemen sebelum pivot
        if customList[j] <= pivot:  # Jika elemen lebih kecil atau sama dengan pivot
            i += 1  # Menggeser batas elemen yang lebih kecil
            customList[i], customList[j] = customList[j], customList[i]  # Menukar posisi elemen

    customList[i + 1], customList[high] = customList[high], customList[i + 1]  # Menempatkan pivot pada posisi yang benar
    return i + 1  # Mengembalikan indeks pivot


def quickSort(customList, low, high):  # Fungsi rekursif Quick Sort
    if low < high:  # Memastikan masih ada data yang perlu diurutkan
        pi = partition(customList, low, high)  # Menentukan posisi pivot

        quickSort(customList, low, pi - 1)  # Mengurutkan bagian kiri pivot
        quickSort(customList, pi + 1, high)  # Mengurutkan bagian kanan pivot


def heapify(customList, n, i):  # Membentuk Max Heap
    largest = i  # Menganggap node saat ini sebagai nilai terbesar

    l = 2 * i + 1  # Menghitung indeks anak kiri
    r = 2 * i + 2  # Menghitung indeks anak kanan

    if l < n and customList[l] > customList[largest]:  # Jika anak kiri lebih besar
        largest = l  # Menjadikan anak kiri sebagai nilai terbesar

    if r < n and customList[r] > customList[largest]:  # Jika anak kanan lebih besar
        largest = r  # Menjadikan anak kanan sebagai nilai terbesar

    if largest != i:  # Jika nilai terbesar bukan parent awal
        customList[i], customList[largest] = customList[largest], customList[i]  # Menukar posisi parent dan child
        heapify(customList, n, largest)  # Memperbaiki heap pada subtree yang berubah


def heapSort(customList):  # Fungsi Heap Sort
    n = len(customList)  # Menghitung jumlah elemen dalam list

    for i in range(int(n/2)-1, -1, -1):  # Membangun Max Heap dari bawah ke atas
        heapify(customList, n, i)  # Memperbaiki struktur heap pada setiap node

    for i in range(n-1, 0, -1):  # Mengambil elemen terbesar satu per satu
        customList[i], customList[0] = customList[0], customList[i]  # Menukar root heap dengan elemen terakhir
        heapify(customList, i, 0)  # Membentuk kembali heap pada sisa elemen


cList = [2, 1, 7, 6, 5, 3, 4, 9, 8]  # Membuat data yang akan diurutkan

heapSort(cList)  # Memanggil fungsi Heap Sort untuk mengurutkan data

print(cList)  # Menampilkan hasil pengurutan ke layar

# jawaban/output:
# [1, 2, 3, 4, 5, 6, 7, 8, 9]