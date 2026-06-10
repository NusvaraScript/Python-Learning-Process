# Strings
nama_depan = "Yusuf"
nama_belakang = "Usman"
makanan = "mie ayam"
email = "nusvaa@test.com"

print()
print(f"Halo {nama_depan}")
print(f"{makanan} enak")
print(f"Email saya {email}")
print()

# Integers
umur = 17
kuantitas = 3
jumlah_siswa = 40

print()
print(f"Umur saya {umur} tahun")
print(f"Saya beli sebanyak {kuantitas} pcs")
print(f"Jumlah siswa di kelas saya adalah {jumlah_siswa}")
print()

# Floats
harga = 3.99
gpa = 3.2
jarak = 10.1

print()
print(f"Harga barang tersebut adalah ${harga}")
print(f"GPA kamu adalah: {gpa}")
print(f"Jarak kamu dari sekolah adalah {jarak}km")
print()

# Booleans
is_siswa = False 
is_dijual = False

print()
print(f"Apakah kamu adalah siswa/siswi: {is_siswa}")

if is_siswa:
    print("Kamu adalah siswa")
else:
    print("Kamu bukan siswa")

if is_dijual:
    print("barang itu dijual")
else:
    print("barang itu tidak ada")
print()