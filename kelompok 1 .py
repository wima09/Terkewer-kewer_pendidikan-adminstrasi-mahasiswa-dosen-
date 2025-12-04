# membuat program pendidikan (mahasiswa dan dosen)

mahasiswa = {}
dosen = {}
list_semester = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14"]

def tambah_data_mahasiswa():
    while True:
        nim = input("masukkan NIM mahasiswa : ")
        if not nim.isdigit():
            print("NIM harus berupa angka!")
            continue

        if len(nim) != 12:
            print("nim harus berupa 12 digit!")
            continue

        if nim in mahasiswa:
            print("NIM mahasiswa sudah ada!")
            continue
        break

    while True:
        nama = input("masukkan nama mahasiswa : ")

        if nama in mahasiswa:
            print("nama mahasiswa sudah ada!")
            continue
        break

    while True:
        tahun_angkatan = input("masukkan tahun angkatan mahasiswa : ")
        if not tahun_angkatan.isdigit():
            print("tahun angkatan harus berupa angka!")
            continue
        tahun_angkatan = int(tahun_angkatan)

        if tahun_angkatan < 2020 or tahun_angkatan > 2025:
            print("tahun angkatan tidak valid!")
            continue
        break

    while True:
        semester = input("masukkan semester berapa mahasiswa : ")
        if semester not in list_semester:
            print("semester tidak valid!")
            continue
        break

    fakultas = input("masukkan fakultas mahasiswa : ")

    prodi = input("masukkan prodi mahasiswa : ")

    while True:
        email = input("masukkan email mahasiswa : ")
        if email.endswith("@gmail.com") == False:
            print("email tidak valid!")
            continue
        break

    total_sks = hitung_sks_mahasiswa()

    mahasiswa[nim] = {
        "nama": nama,
        "tahun": tahun_angkatan,
        "semester": semester,
        "fakultas": fakultas,
        "prodi": prodi,
        "email": email,
        "total_sks": total_sks
        }
        
    print("data mahasiswa berhasil ditambahkan") 
    return menu_mahasiswa()

def tambah_data_dosen():
    while True:
        nidn = input("masukkan NIDN dosen : ")
        if len(nidn) != 10:
            print("nidn harus berjumlah 10 digit")
            continue

        if nidn in dosen:
            print("NIDN dosen sudah ada!")
            continue
        break
    
    nama = input("masukkan nama dosen : ")
    fakultas = input("masukkan fakultas dosen : ")
    prodi = input("masukkan prodi dosen : ")
    matkul = input("masukkan mata kuliah yang diampu dosen : ")
    email = input("masukkan email dosen : ")
    
    dosen[nidn] = {
        "nama": nama,
        "fakultas": fakultas,
        "prodi": prodi,
        "matkul": matkul,
        "email": email
    }

    print("data dosen berhasil ditambahkan")
    return menu_dosen()

def tampilkan_data_mahasiswa():
    if not mahasiswa:
        print("tidak ada data mahasiswa.")
        return menu_mahasiswa()

    print("-----DAFTAR MAHASISWA-----")
    for nim, data in mahasiswa.items():
        print("NIM:", nim, "| Nama:", data["nama"], "| Tahun:", data["tahun"], "| Semester:", data["semester"], "| Fakultas:", data["fakultas"], "| Prodi:", data["prodi"], "| Email:", data["email"], "| Total sks:",data["total_sks"])
    print(menu_mahasiswa())


def tampilkan_data_dosen():
    if not dosen:
        print("tidak ada data dosen.")
        return menu_dosen()
    
    print("-----DAFTAR DOSEN-----")
    for nidn, data in dosen.items():
        print("NIDN:", nidn,"| Nama:", data["nama"], "| Fakultas:", data["fakultas"], "| Prodi:", data["prodi"], "| Mata Kuliah:", data["matkul"], "| Email:", data["email"])
    print()
    return menu_dosen()

def cari_data_mahasiswa():
    nim = input("masukkan NIM mahasiswa yang ingin dicari : ")
    if nim not in mahasiswa:
        print("mahasiswa tidak ditemukan")
        return menu_mahasiswa()
    
    data = mahasiswa[nim]
    print("NIM:", nim, "| Nama:", data["nama"], "| Tahun:", data["tahun"], "| Semester:", data["semester"], "| Fakultas:", data["fakultas"], "| Prodi:", data["prodi"], "| Email:", data["email"], "| Total sks",data["total_sks"])
    print()

def cari_data_dosen():
    nidn = input("masukkan NIDN dosen yang ingin dicari : ")
    if nidn not in dosen:
        print("dosen tidak ditemukan")
        return menu_dosen()
    
    data = dosen[nidn]
    print("NIDN:", nidn, "| Nama:", data["nama"], "| Fakultas:", data["fakultas"], "| Prodi:", data["prodi"], "| Mata Kuliah:", data["matkul"], "| Email:", data["email"])
    print()

def hapus_data_mahasiswa():
    nim = input("masukkan NIM mahasiswa yang ingin dihapus : ")
    if nim in mahasiswa:
        del mahasiswa[nim]
        print("data mahasiswa berhasil dihapus")
    else:
        print("mahasiswa tidak ditemukan")
        return menu_mahasiswa()

def hapus_data_dosen():
    nidn = input("masukkan NIDN dosen yang ingin dihapus : ")
    if nidn in dosen:
        del dosen[nidn]
        print("data dosen berhasil dihapus")
    else:
        print("dosen tidak ditemukan")
        return menu_dosen()

def update_data_mahasiswa():
    while True:
        nim = input("masukkan NIM mahasiswa yang ingin di update : ")
        if nim not in mahasiswa:
            print("mahasiswwa tidak ditemukan")
            continue
        break

    menu_update_mahasiswa(nim)
    
def menu_update_mahasiswa(nim):
    print("-----UPDATE DATA MAHASISWA-----")
    print("Masukkan data mahasiswa yang akan diupdate:")
    print("1. NIM")
    print("2. Nama")
    print("3. Tahun Angkatan")
    print("4. Semester")
    print("5. Fakultas")
    print("6. Prodi")
    print("7. Email")
    print("8. kembali")
    print("9. Total SKS")
    pilih = input("Pilih data yang ingin diupdate (1-9): ")

    while True:
        if pilih == "1":
            while True:
                nim_baru = input("masukkan NIM mahasiswa baru : ")
                if nim_baru in mahasiswa:
                    print("NIM mahasiswa sudah ada!")
                    continue
                break
            mahasiswa[nim_baru] = mahasiswa.pop(nim)
            print("NIM mahasiswa berhasil di update")
        elif pilih == "2":
            while True:
                nama_baru = input("masukkan nama mahasiswa baru : ")
                if nama_baru in mahasiswa:
                    print("nama mahasiswa sudah ada!")
                    continue
                break
            mahasiswa[nim]["nama"] = nama_baru
            print("nama mahasiswa berhasil di update")
        elif pilih == "3":
            while True:
                tahun_baru = int(input("masukkan tahun angkatan mahasiswa baru : "))
                if tahun_baru < 2020 or tahun_baru > 2025:
                    print("tahun angkatan tidak valid!")
                    continue
                break
            mahasiswa[nim]["tahun"] = tahun_baru
            print("tahun angkatan mahasiswa berhasil di update")
        elif pilih == "4":
            while True:
                semester_baru = input("masukkan semester berapa mahasiswa baru : ")
                if semester_baru not in list_semester:
                    print("semester tidak valid!")
                    continue
                break
            mahasiswa[nim]["semester"] = semester_baru
            print("semester mahasiswa berhasil di update")
        elif pilih == "5":
            fakultas_baru = input("masukkan fakultas mahasiswa baru : ")
            mahasiswa[nim]["fakultas"] = fakultas_baru
            print("fakultas mahasiswa berhasil di update")
        elif pilih == "6":
            prodi_baru = input("masukkan prodi mahasiswa baru : ")
            mahasiswa[nim]["prodi"] = prodi_baru
            print("prodi mahasiswa berhasil di update")
        elif pilih == "7":
            while True:
                email_baru = input("masukkan email mahasiswa baru : ")
                if email_baru.endswith("@gmail.com") == False:
                    print("email tidak valid!")
                    continue
                break
            mahasiswa[nim]["email"] = email_baru
            print("email mahasiswa berhasil di update")
        elif pilih == "8":
            menu_mahasiswa()
        elif pilih == "9":
            total_sks_baru = hitung_sks_mahasiswa()
            mahasiswa[nim]["total_sks"] = total_sks_baru
            print("total SKS mahasiswa berhasil di update")
        else:
            print("pilihan tidak valid, silahkan coba lagi.")
            continue
        break

def update_data_dosen():
    while True:
        nidn = input("masukkan NIDN dosen yang ingin di update : ")
        if nidn not in dosen:
            print("dosen tidak ditemukan")
            continue
        break
    
    menu_update_dosen(nidn)
    
def menu_update_dosen(nidn):
    print("-----UPDATE DATA DOSEN-----")
    print("Masukkan data dosen yang akan diupdate:")
    print("1. NIDN")
    print("2. Nama")
    print("3. Fakultas")
    print("4. Prodi")
    print("5. Mata Kuliah")
    print("6. Email")
    print("7. kembali")
    pilih = input("Pilih data yang ingin diupdate (1-7): ")

    while True:
        if pilih == "1":
            nidn_baru = input("masukkan NIDN dosen baru : ")
            dosen[nidn_baru] = dosen.pop(nidn)
            print("NIDN dosen berhasil di update")
        elif pilih == "2":
            nama_baru = input("masukkan nama dosen baru : ")
            dosen[nidn]["nama"] = nama_baru
            print("nama dosen berhasil di update")
        elif pilih == "3":
            fakultas_baru = input("masukkan fakultas dosen baru : ")
            dosen[nidn]["fakultas"] = fakultas_baru
            print("fakultas dosen berhasil di update")
        elif pilih == "4":
            prodi_baru = input("masukkan prodi dosen baru : ")
            dosen[nidn]["prodi"] = prodi_baru
            print("prodi dosen berhasil di update")
        elif pilih == "5":
            matkul_baru = input("masukkan mata kuliah dosen baru : ")
            dosen[nidn]["matkul"] = matkul_baru
            print("mata kuliah dosen berhasil di update")
        elif pilih == "6":
            email_baru = input("masukkan email dosen baru : ")
            dosen[nidn]["email"] = email_baru
            print("email dosen berhasil di update")
        elif pilih == "7":
            menu_dosen()
        else:
            print("pilihan tidak valid, silahkan coba lagi.")
            continue
        break

def hitung_sks_mahasiswa():
    print("-----HITUNG SKS MAHASISWA-----")
    total_sks = 0
    while True:
        total = input("masukkan total matakuliah yang di ambil : ")
        if not total.isdigit():
            print("total matakuliah harus berupa angka!")
            continue
            total = int(total)
        elif total < "1" and total > "8":
            print("total matakuliah tidak bisa minus dan tidak bisa lebih dari 10")
            continue
        break

    for i in range(int(total)):
        while True:
            sks = input(f"masukkan SKS matakuliah ke {i+1} : ")
            if not sks.isdigit():
                print("SKS harus berupa angka!")
                continue
            break
        total_sks += int(sks)
    print("total SKS yang di ambil mahasiswa adalah :", total_sks)
    return total_sks

def menu_utama():
    while True:
            print("----PILIH MANAJEMEN DOSEN ATAU MAHASISWA----")
            print("1. Dosen")
            print("2. Mahasiswa")
            pilihan = input("Pilih menu dari (1-2) : ")
            if pilihan == "1":
                menu_dosen()
            elif pilihan == "2":
                menu_mahasiswa()
            else:
                print("pilihan tidak valid, silahkan coba lagi.")
                continue
            break

def menu_dosen():
    while True:
        print("-----MENU DOSEN-----")
        print("1. tampilkan semua data dosen")
        print("2. cari data dosen")
        print("3. tambah data dosen")
        print("4. hapus data dosen")
        print("5. update data dosen")
        print("6. kembali ke menu utama")
        pilih_dosen = input("pilih menu dari (1-6) : ")

        if pilih_dosen == "1":
            tampilkan_data_dosen()
        elif pilih_dosen == "2":
            cari_data_dosen()
        elif pilih_dosen == "3":
            tambah_data_dosen()
        elif pilih_dosen == "4":
            hapus_data_dosen()
        elif pilih_dosen == "5":
            update_data_dosen()
        elif pilih_dosen == "6":
            menu_utama()
        else:
            print("pilihan tidak valid, silahkan coba lagi.")
            continue 
        break

def menu_mahasiswa():
    while True:
        print("-----MENU MAHASISWA-----")
        print("1. tampilkan semua data mahasiswa")
        print("2. cari data mahasiswa")
        print("3. tambah data mahasiswa")
        print("4. hapus data mahasiswa")
        print("5. update data mahasiswa")
        print("6. kembali ke menu utama")
        pilih_mahasiswa = input("pilih menu dari (1-6) : ")

        if pilih_mahasiswa == "1":
            tampilkan_data_mahasiswa()
        elif pilih_mahasiswa == "2":
            cari_data_mahasiswa()
        elif pilih_mahasiswa == "3":
            tambah_data_mahasiswa()
        elif pilih_mahasiswa == "4":
            hapus_data_mahasiswa()
        elif pilih_mahasiswa == "5":
            update_data_mahasiswa()
        elif pilih_mahasiswa == "6":
            menu_utama()
        else:
            print("pilihan tidak valid, silahkan coba lagi.")
            continue 
        break
menu_utama()