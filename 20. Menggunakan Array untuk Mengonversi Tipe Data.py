import array

# Membuat array dari list float
float_arr = array.array('f', [1.1, 2.2, 3.3])

# Mengonversi setiap elemen menjadi string
string_arr = array.array('u', [str(num) for num in float_arr])

print("Array string hasil konversi:", string_arr)
# Fungsi: Mengonversi tipe data array menjadi yang lain.
# Kondisi: Ketika Anda perlu melakukan konversi antara tipe data array.
