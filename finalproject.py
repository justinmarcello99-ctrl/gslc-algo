while True:
    print("SELAMAT DATANG DI SELF ORDER CAFE MINANG")
    print("=====MENU=====")
    print("1. List Menu")
    print("2. Daftar Pesanan Saat Ini")
    print("3. Edit Pesanan")
    print("4. Exit")
    menu=input("Pilih (1-4): ")

    if(menu.isnumeric() == False):
        print("Masukkan Angka: ")
        continue

    match menu:

        case "1":
