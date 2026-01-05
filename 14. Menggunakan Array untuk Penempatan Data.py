import array

# Menempatkan data array yang diurutkan
data = array.array('i', [10, 20, 30, 40])

print("Data asli:", data)

# Menempatkan data dengan menambahkan pada akhir
data.append(50)

print("Data setelah penempatan:", data)
# Fungsi: Menambahkan elemen baru ke array untuk memelihara data.
# Kondisi: Ketika Anda perlu memperbarui data dengan elemen baru.
