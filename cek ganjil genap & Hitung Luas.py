def cek_ganjil_genap(angka):
    if angka % 2 == 0:
        return "Ini Bilangan Genap"
    else:
        return "Ini Bilangan Ganjil"

def hitung_luas(panjang, lebar):
    return panjang * lebar

while True:
    print("\n~~MENU~~")
    print("1. Cek Bilangan Ganjil/Genap")
    print("2. Hitung Luas Persegi Panjang")
    print("3. Keluar")

    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        try:
            angka = int(input("Masukkan bilangan: "))
            print("Hasil:", cek_ganjil_genap(angka))
        except ValueError:
            print("Input harus berupa angka!")

    elif pilihan == "2":
        try:
            panjang = float(input("Masukkan panjang: "))
            lebar = float(input("Masukkan lebar: "))
            print("Luas Persegi Panjang =", hitung_luas(panjang, lebar))
        except ValueError:
            print("Input harus berupa angka!")

    elif pilihan == "3":
        print("Program selesai.")
        break

    else:
        print("!!Silahkan pilih menu diatas!!")