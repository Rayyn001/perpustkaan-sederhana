import os
import time

perpustakaan = [
    {"judul":"cantik itu luka", "penulis": "Eka Kurniawan", "tahun_terbit": 2015,"stok":1},
    {"judul":"laut bercerita", "penulis": "Leila S. Chudori", "tahun_terbit": 2013,"stok":1},
    {"judul":"laskar pelangi", "penulis": "Andrea Hirata", "tahun_terbit": 2005,"stok":1},
    {"judul":"bumi manusia", "penulis": "Pramoedya Ananta Toer", "tahun_terbit": 1980,"stok":1},
    {"judul":"sang pemimpi", "penulis": "Andrea Hirata", "tahun_terbit": 2006,"stok":1},
    {"judul":"tetralogi pulau buru", "penulis": "Pramoedya Ananta Toer", "tahun_terbit": 1980,"stok":1},
    {"judul":"perburuan", "penulis": "Pramoedya Ananta Toer", "tahun_terbit": 1961,"stok":1},
    {"judul":"sitti nurbaya", "penulis": "Marah Rusli", "tahun_terbit": 1922,"stok":1},
    {"judul":"harimau! harimau!", "penulis": "Mochtar Lubis", "tahun_terbit": 1975,"stok":1},
    {"judul":"orang-orang bloomington", "penulis": "Budi Darma", "tahun_terbit": 1980,"stok":1}
]


def tampilkan_buku(perpustakaan):
                    print("Daftar Buku:")
                    for buku in perpustakaan:
                        print(f'{buku["judul"]} penulis: {buku["penulis"]} stok: {buku["stok"]}')
                    print("\nJumlah Buku:", sum(buku["stok"] for buku in perpustakaan))
os.system('cls')
teks = '''SELAMAT DATANG DI PERPUSTAKAAN ONLINE 
LOGIN SEBAGAI ?'''

for huruf in teks:
    print(huruf, end='', flush=True)
    time.sleep(0.05)

def menu():
    while True:
        pilihan = input('''
                        1. ADMIN
                        2. MAHASISWA 
                        3. KELUAR 
                        INPUT ANGKA: ''')

        if pilihan == "1":
            os.system('cls')
            print("Silahkan login terlebih dahulu")
            usename = input("Masukkan username anda: ")
            password = input("Masukkan password: ")

            if usename == "awang1":
                if password == "awangga123":
                    os.system('cls')
                    input('Login berhasil. Tekan enter untuk lanjut ke menu')
                    
                    while True:
                        os.system('cls')
                        pilihan_admin = input('''
                                              MENU ADMIN ADALAH:
                                              1. Tampilan Menu Buku
                                              2. Tambah Buku
                                              3. Hapus Buku
                                              4. Keluar
                                              MASUKKAN INPUT NOMOR: ''')

                        if pilihan_admin == "1":
                            os.system('cls')
                            print("Daftar Buku:")
                            for i in range(len(perpustakaan)):
                                buku1 = perpustakaan[i]
                                print(f'{i + 1}. {buku1["judul"]} (stok: {buku1["stok"]})')
                            print("Jumlah Buku:", len(perpustakaan))
                            input("Tekan enter untuk kembali ke menu")

                        elif pilihan_admin == "2":
                            os.system('cls')
                            buku_baru = input("Masukkan judul buku baru: ")
                            penulis_buku = input("masukan nama penulis: ")
                            stok_baru = int(input("Masukkan jumlah stok: "))
                            perpustakaan.append({"judul": buku_baru,"penulis":penulis_buku ,"stok": stok_baru})
                            print(f"Buku '{buku_baru}' telah ditambahkan")
                            input("Tekan enter untuk kembali ke menu")

                        elif pilihan_admin == "3":
                            os.system('cls')
                            print("Daftar buku:")
                            for i in range(len(perpustakaan)):
                                buku1 = perpustakaan[i]
                                print(f'{i + 1}. {buku1["judul"]} (stok: {buku1["stok"]})')

                            hapus_buku = input("Masukkan nomor buku yang akan dihapus (pisahkan dengan koma, maks 10): ")
                            nomor_buku = [int(n) for n in hapus_buku.split(",") if n.isdigit()]

                            if len(nomor_buku) > 10:
                                print("Buku yang di hapus hanya bisa 10")
                            else:
                                for n in sorted(nomor_buku, reverse=True):
                                    if 1 <= n <= len(perpustakaan):
                                        buku_hapus = perpustakaan.pop(n - 1)
                                        print(f"Buku '{buku_hapus['judul']}' telah dihapus")
                                    else:
                                        print(f"Nomor buku {n} tidak valid")
                            input("Tekan enter untuk kembali ke menu")

                        elif pilihan_admin == "4":
                            os.system('cls')
                            print("Keluar")
                            break

                        else:
                            os.system('cls')
                            print("Pilihan tidak valid. Silakan coba lagi")
                            input("Tekan enter untuk kembali ke menu")

                else:
                    os.system('cls')
                    print("Password salah")
                    input("Tekan enter untuk mencoba lagi")
            else:
                os.system('cls')
                print("Username salah")
                input("Tekan enter untuk mencoba lagi")
    
        elif pilihan == "2":
            while True:
                tampilkan_buku(perpustakaan)
                print("Halo mahasiswa, apa yang sedang kamu inginkan?")
                print("1. mencari buku")
                print("2. meminjam buku")
                print("3. mengembalikan buku")
                print("4. keluar")

                pilihan_mahasiswa = input("Masukkan pilihanmu sesuai angka di atas: ")
                if pilihan_mahasiswa == "1":
                    cari_buku = input("Masukkan judul atau penulis buku yang ingin dicari: ")
                    cari_buku2 = [buku for buku in perpustakaan if cari_buku in buku["judul"]]
                    if cari_buku2:
                        print("Buku yang ditemukan:")
                        for buku in cari_buku2:
                            print(f'{buku["judul"]} (stok: {buku["stok"]})')
                    else:
                        print("Buku tidak ditemukan.")
                elif pilihan_mahasiswa == "2":
                    judul = input("Judul Buku yang ingin dipinjam: ")
                    for buku in perpustakaan:
                        if judul in buku["judul"]:
                            if buku["stok"] > 0:
                                buku["stok"] -= 1
                                print(f'Anda telah meminjam "{buku["judul"]}".')
                            else:
                                print("Stok habis.")
                                break
                        else:
                            print("Buku tidak tersedia.")
                elif pilihan_mahasiswa == "3":
                    judul = input("Judul Buku yang ingin dikembalikan: ")
                    for buku in perpustakaan:
                        if judul in buku["judul"]:
                            buku["stok"] += 1
                            print(f'Anda telah mengembalikan "{buku["judul"]}".')
                            break
                        else:
                            print("Buku tidak ditemukan dalam daftar perpustakaan.")
                elif pilihan_mahasiswa == "4":
                    break
                else:
                    print("Ulangi lagi.")      
        elif pilihan == "3":
            os.system('cls')
            print("Keluar")
            break

        else:
            os.system('cls')
            print("Gabisa bg")
            input("Tekan enter untuk mencoba lagi")

menu()