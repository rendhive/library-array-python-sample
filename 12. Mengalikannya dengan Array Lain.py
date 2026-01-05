import array

arr1 = array.array('i', [1, 2, 3])
arr2 = array.array('i', [4, 5, 6])

# Mengalikan elemen array menggunakan komprehensi
product_arr = array.array('i', [a * b for a, b in zip(arr1, arr2)])

print("Hasil perkalian elemen:", product_arr)
# Fungsi: Mengalikan elemen dari dua array yang berbeda.
# Kondisi: Ketika Anda perlu melakukan operasi matematika pada elemen array.
