nilai_mahasiswa = [70, 80, 90, 75, 85]

def tampilkan_nilai(data):
    print(f"Daftar Nilai: {data}\n")

def tambah_nilai(data, nilai_baru):
    print(f"Tambah nilai: {nilai_baru}")
    data.append(nilai_baru)
    print("Data setelah ditambah:")
    print(f"{data}\n")

def hapus_nilai(data, nilai_hapus):
    print(f"Hapus nilai: {nilai_hapus}")
    if nilai_hapus in data:
        data.remove(nilai_hapus)
        print("Data setelah dihapus:")
        print(f"{data}\n")
    else:
        print(f"Nilai {nilai_hapus} tidak ditemukan.\n")

def hitung_statistik(data):
    if not data:
        print("Data kosong.")
        return
    
    total = 0
    for nilai in data:
        total += nilai
    rata_rata = total / len(data)
    
    tertinggi = data[0]
    terendah = data[0]
    for nilai in data:
        if nilai > tertinggi:
            tertinggi = nilai
        if nilai < terendah:
            terendah = nilai
            
    print(f"Rata-rata nilai: {rata_rata:.1f}")
    print(f"Nilai tertinggi: {tertinggi}")
    print(f"Nilai terendah: {terendah}\n")

tampilkan_nilai(nilai_mahasiswa)
tambah_nilai(nilai_mahasiswa, 95)
hapus_nilai(nilai_mahasiswa, 75)
hitung_statistik(nilai_mahasiswa)