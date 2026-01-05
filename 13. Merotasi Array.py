import array

arr = array.array('i', [1, 2, 3, 4, 5])

# Merotasi array ke kanan
def rotate_array(arr):
    first = arr.pop()
    arr.insert(0, first)

rotate_array(arr)

print("Array setelah rotasi ke kanan:", arr)
# Fungsi: Melakukan rotasi pada array.
# Kondisi: Ketika Anda perlu mengubah urutan elemen dalam array.
