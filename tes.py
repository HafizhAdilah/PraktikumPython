angka = 12
b=9.9
nama = "qwerty"
list_angka = [1,2,3,4,5]
list_angka.append(6)

type_angka = type(angka)
type_nama = type(nama)
type_list_angka = type(list_angka)

print(angka)
print(nama)
print(list_angka)
print("ular python")
print(b)
print(list_angka)

print(type_angka)
print(type_nama)
print(type_list_angka)
print(type(b))

listBelanja=["beras","minyak","telur"]
listBelanja.append("gula")
listBelanja.append("kopi")
print(listBelanja)
for item in listBelanja:
    print(item)

harga_belanja = {
    "beras" : 12000,
    "minyak" : 17000,
    "telur" : 24000,
    "gula" : 15000,
    "kopi" : 20000
}

total = sum(harga_belanja.values())
print("Total harga belanja: ", total)


import math

# Fungsi luas dan keliling lingkaran
def hitung_lingkaran(r):
    luas = math.pi * r**2
    keliling = 2 * math.pi * r
    return luas, keliling

# Contoh penggunaan
jari_jari = 7
luas, keliling = hitung_lingkaran(jari_jari)
print("Luas lingkaran:", luas)
print("Keliling lingkaran:", keliling)


usia = int(input("Masukkan usia: "))

if 0 <= usia <= 13:
    print("Anak")
elif 14 <= usia <= 24:
    print("Remaja")
elif 25 <= usia <= 49:
    print("Dewasa")
elif usia >= 50:
    print("Lansia")
else:
    print("Usia tidak valid")