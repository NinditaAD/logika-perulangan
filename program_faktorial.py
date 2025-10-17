# silahkan hitung nilai faktorial dari inputan yang dilakukan melalui keyboard
# 4! = 1x2x3x4

angka = int(input("Masukkan angka faktorial : "))
hasil = 1
for i in range(1,angka+1):
    hasil=hasil*i
print("Hasil {}: adalah {}".format(angka, hasil))