print("Program Layanan Logistik Sederhana (CRUD)")
import time
import qrcode

admin_akun = {"admin": "123"}

logistik = {}  

def input_resi():
    while True:
        resi = input("Masukkan Nomor Resi: ")
        if resi == "":
            print("Nomor resi tidak boleh kosong!")
            continue

        if " " in resi:
            print("Nomor resi tidak boleh mengandung spasi!")
            continue

        if not resi.isalnum():
            print("Nomor resi harus kombinasi huruf & angka!")
            continue

        if len(resi) < 10:
            print("Minimal 10 karakter!")
            continue
        
        if len(resi) > 20:
            print("Maksimal 20 karakter!")
            continue
        
        resi = resi.upper()
    
        if resi in logistik:
            print("Nomor resi sudah terdaftar!")
            continue

        return resi

def input_nama(name):
    while True:
        nama = input(name)
        if nama == "":
            print("Nama tidak boleh kosong!")
            continue
        if not nama.isalnum():
            print("Nama hanya huruf & angka!")
            continue
        if len(name) < 5 :
            print("Minimal 5 karakter!")
            continue
        if len(name) > 20:
            print("Maksimal 20 karakter!")
            continue

        return nama

def input_harga():
    while True:
        harga = input("Masukkan harga barang: ")
        if harga == "":
            print("Harga tidak boleh kosong!")
            continue
        if not harga.isdigit():
            print("Harga harus angka!")
            continue
        return int(harga)

def input_berat():
    while True:
        berat = input("Masukkan berat barang (kg): ")
        if berat == "":
            print("Berat tidak boleh kosong!")
            continue
        try:
            berat_float = float(berat)
            if berat_float <= 0:
                print("Berat harus lebih dari 0!")
                continue
            return berat_float
        except:
            print("Berat harus angka!")

def input_cod():
    while True:
        cod = input("Apakah COD? (ya/tidak): ").lower()
        if cod not in ["ya", "tidak"]:
            print("Jawaban harus 'ya/tidak'")
            continue
        return cod == "ya"

def input_alamat():
    while True:
        alamat = input("Masukkan alamat (minimal 5 kata): ").strip()
        if alamat == "":
            print("Alamat tidak boleh kosong!")
            continue
        
        kata = alamat.split()
        if len(kata) < 5:
            print("Alamat harus terdiri dari minimal 5 kata!")
            continue
        
        return alamat
    
def input_status():
    while True:
        status = input("Status paket (Proses/Dikirim/Sampai): ").lower()
        if status not in ["proses", "dikirim", "sampai"]:
            print("Status tidak valid!")
            continue
        return status

def input_kategori():
    while True:
        print("Kategori Paket: Regular / Kilat / Hemat")
        kategori = input("Masukkan kategori: ").lower()
        if kategori not in ["regular", "kilat", "hemat"]:
            print("Kategori salah!")
            continue
        return kategori

def input_kota_asal():
    while True:
        kota = input("Paket dikirim dari kota: ")
        if kota == "":
            print("Tidak boleh kosong!")
            continue
        return kota

def input_jarak():
    while True:
        jarak = input("Perkiraan jarak ke tujuan (km): ")
        try:
            j = float(jarak)
            if j <= 0:
                print("Jarak harus lebih dari 0!")
                continue
            return j
        except:
            print("Jarak harus angka!")

def estimasi_sampai(status, kategori):
    if kategori == "regular":
        base = "3-5 hari"
    elif kategori == "kilat":
        base = "1-2 hari"
    else:
        base = "4-7 hari"

    if status == "sampai":
        return "Paket telah sampai"

    return base

def hitung_total_biaya(harga, berat, jarak):
    return harga + (berat * 10000) + (jarak * 2500)

def generate_qr(resi):
    qr = qrcode.make(f"Resi: {resi}")
    filename = f"qr_{resi}.png"
    qr.save(filename)
    return filename

def tambah_paket():
    print("\n=== Tambah Paket ===")
    resi = input_resi()
    pengirim = input_nama("Nama pengirim: ")
    penerima = input_nama("Nama penerima: ")
    harga = input_harga()
    berat = input_berat()
    cod = input_cod()
    alamat = input_alamat()
    status = "proses"
    kategori = input_kategori()
    kota_asal = input_kota_asal()
    jarak = input_jarak()

    total_biaya = hitung_total_biaya(harga, berat, jarak)
    qr = generate_qr(resi)
    waktu = time.strftime("%Y-%m-%d %H:%M:%S")
    estimasi = estimasi_sampai(status, kategori)

    logistik[resi] = {
        "pengirim": pengirim,
        "penerima": penerima,
        "harga": harga,
        "berat": berat,
        "total_biaya": total_biaya,
        "cod": cod,
        "qr": qr,
        "alamat": alamat,
        "status": status,
        "kategori": kategori,
        "kota_asal": kota_asal,
        "jarak": jarak,
        "waktu_pesanan": waktu,
        "estimasi": estimasi,
        "history": [f"{waktu} - Status: {status}"]
    }

    print("Paket berhasil ditambahkan dengan status awal: Proses!")

def tampilkan_paket():
    print("\n=== Daftar Paket ===")
    if not logistik:
        print("Belum ada paket.")
        return

    for resi, info in logistik.items():
        print(f"\nNomor Resi : {resi}")
        print(f"Pengirim   : {info['pengirim']}")
        print(f"Penerima   : {info['penerima']}")
        print(f"Harga      : Rp {info['harga']}")
        print(f"Berat      : {info['berat']} kg")
        print(f"Total Biaya: Rp {info['total_biaya']}")
        print(f"COD        : {'Ya' if info['cod'] else 'Tidak'}")
        print(f"QR Code       : {info['qr']} (buka file ini untuk lihat kode QR yaa)")
        print(f"Alamat Penerima    : {info['alamat']}")
        print(f"Status     : {info['status']}")
        print(f"Kategori   : {info['kategori']}")
        print(f"Kota Asal  : {info['kota_asal']}")
        print(f"Jarak      : {info['jarak']} km")
        print(f"Estimasi   : {info['estimasi']}")
        print("Riwayat Status:")
        for h in info["history"]:
            print(" -", h)
        print(f"Waktu Pesanan: {info['waktu_pesanan']}")

def update_status():
    print("\n=== Update Status Pengiriman ===")
    
    if not logistik:
        print("Belum ada paket yang terdaftar.")
        return

    resi_input = input("Masukkan nomor resi paket: ").strip()
    if resi_input == "":
        print("Nomor resi tidak boleh kosong!")
        return

    resi_input = resi_input.upper() 

    if resi_input not in logistik:
        print("Resi tidak ditemukan.")
        return

    status_sekarang = logistik[resi_input]["status"]
    waktu_sekarang = time.strftime("%Y-%m-%d %H:%M:%S")

    if status_sekarang == "proses":
        status_baru = "dikirim"
        print("Mengubah status: PROSES -> DIKIRIM")
        
    elif status_sekarang == "dikirim":
        status_baru = "sampai"
        print("Mengubah status: DIKIRIM -> SAMPAI")
        
    elif status_sekarang == "sampai":
        print("Paket sudah sampai. Tidak dapat mengubah status lagi.")
        return
        
    else:
        print("Status tidak valid.")
        return

    logistik[resi_input]["status"] = status_baru
    logistik[resi_input]["estimasi"] = estimasi_sampai(status_baru, logistik[resi_input]["kategori"])
    logistik[resi_input]["history"].append(f"{waktu_sekarang} - Status diubah ke: {status_baru}")

    if status_baru == "sampai":
        print("Notifikasi: Paket sudah sampai di tujuan.")

    print("Status berhasil diperbarui.")

def cari_barang():
    print("\n=== CARI DATA ===")
    if not logistik:
        print("Belum ada paket.")
        return

    resi = input("Masukkan nomor resi: ").strip()
    if resi == "":
        print("Nomor resi tidak boleh kosong!")
        return

    resi = resi.upper()

    if resi not in logistik:
        print("Resi tidak ditemukan!")
        return

    info = logistik[resi]
    tampilkan_detail_paket(resi, info)

def hapus_paket():
    print("\n=== Hapus Paket ===")
    if not logistik:
        print("Belum ada paket.")
        return
    resi = input("Nomor resi: ")

    if resi not in logistik:
        print("Resi tidak ditemukan!")
        return

    del logistik[resi]
    print("Paket dihapus.")

def tampilkan_detail_paket(resi, info):
    """Fungsi bantu untuk menampilkan detail satu paket dengan rapi."""
    print(f"\n=== Detail Paket (Resi: {resi}) ===")
    print(f"Nomor Resi         : {resi}")
    print(f"Pengirim           : {info['pengirim']}")
    print(f"Penerima           : {info['penerima']}")
    print(f"Harga              : Rp {info['harga']}")
    print(f"Berat              : {info['berat']} kg")
    print(f"Total Biaya        : Rp {info['total_biaya']}")
    print(f"COD                : {'Ya' if info['cod'] else 'Tidak'}")
    print(f"QR Code            : {info['qr']}")
    print(f"Alamat Penerima    : {info['alamat']}")
    print(f"Status             : {info['status']}")
    print(f"Kategori           : {info['kategori']}")
    print(f"Kota Asal          : {info['kota_asal']}")
    print(f"Jarak              : {info['jarak']} km")
    print(f"Estimasi Sampai    : {info['estimasi']}")
    print("Riwayat Status:")
    for h in info["history"]:
        print(" -", h)
    print(f"Waktu Pesanan      : {info['waktu_pesanan']}")

def hapus_paket():
    print("\n=== Hapus Paket ===")
    if not logistik:
        print("Belum ada paket.")
        return

    resi = input("Nomor resi: ").strip()
    if resi == "":
        print("Nomor resi tidak boleh kosong!")
        return

    resi = resi.upper()

    if resi not in logistik:
        print("Resi tidak ditemukan!")
        return

    del logistik[resi]
    print("Paket dihapus.")

def login():
    print("\n===== LOGIN SISTEM =====")
    print("1. Login Admin")
    print("2. Login User")
    print("3. Keluar")

    pilih = input("Pilih (1-3): ")

    if pilih == "1":
        username = input("Username Admin: ")
        password = input("Password: ")

        if username in admin_akun and admin_akun[username] == password:
            print("Login admin berhasil!")
            menu_admin()
        else:
            print("Login gagal!")
            login()

    elif pilih == "2":
        print("Login sebagai user berhasil!")
        menu_user()

    elif pilih == "3":
        print("Keluar dari program.")
        exit()

    else:
        print("Pilihan tidak valid!")
        login()

def menu_admin():
    while True:
        print("\n===== MENU ADMIN =====")
        print("1. Tambah Paket")
        print("2. Lihat Paket")
        print("3. Update Status")
        print("4. Cari Data")
        print("5. Hapus Paket")
        print("6. Logout")

        p = input("Pilih menu: ")

        if p == "1":
            tambah_paket()
        elif p == "2":
            tampilkan_paket()
        elif p == "3":
            update_status()
        elif p == "4":
            cari_barang()
        elif p == "5":
            hapus_paket()
        elif p == "6":
            login()
        else:
            print("Pilihan tidak valid!")

def menu_user():
    while True:
        print("\n===== MENU USER =====")
        print("1. Lihat Paket")
        print("2. Cari Data")
        print("3. Logout")

        p = input("Pilih menu: ")

        if p == "1":
            tampilkan_paket()
        elif p == "2":
            cari_barang()
        elif p == "3":
            login()
        else:
            print("Pilihan tidak valid!")

login()