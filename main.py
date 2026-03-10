# ======= CALON OSIS TAHUN 2026/2027 =====

users = {
    "admin": "12345",
    "Murid100": "OSISROLAS"
}

max_attempts = 3
attempt = 0
login_berhasil = False

print("LOGIN SISWA")

while attempt < max_attempts:
    username = input("Masukkan username: ")
    password = input("Masukkan password: ")

    if username in users and users[username] == password:
        print("LOGIN BERHASIL!!!", username)
        login_berhasil = True
        break
    else:
        attempt += 1
        print("NAMA ATAU PASSWORD SALAH!!!")
        print("Sisa percobaan:", max_attempts - attempt)
if not login_berhasil:
    print("ANDA BUKAN CASIS!")
    exit()


# ===== DAFTAR SISWA OSIS =====
daftar_siswa = []

# Tambah siswa
def tambah_siswa():
    nama = input("Masukkan nama siswa yang ditambahkan: ")
    daftar_siswa.append(nama)
    print("Siswa berhasil ditambahkan.")
    print("Jumlah siswa OSIS sekarang:", len(daftar_siswa))
# Tampilkan siswa
def tampilkan_siswa():
    if len(daftar_siswa) == 0:
        print("Belum ada siswa OSIS.")
    else:
        print("\nDaftar Siswa OSIS Yang diterima:")
        for i, siswa in enumerate(daftar_siswa, start=1):
            print(i, ".", siswa)
# Menu utama
while True:
    print("\n===== CASIS =====")
    print("1. Tambah Siswa")
    print("2. Lihat Daftar Siswa")
    print("3. Keluar")

    pilihan = input("Masukkan pilihan (1/2/3): ")

    if pilihan == "1":
        tambah_siswa()

    elif pilihan == "2":
        tampilkan_siswa()

    elif pilihan == "3":
        print("Keluar dari program.")
        break

    else:
        print("Pilihan tidak valid.")