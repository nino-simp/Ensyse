#fungsi untuk menghitung kualitas batch produksi
def hitung_kualitas_batch(batch_parts):
    total_part = len(batch_parts)
    jumlah_cacat = 0

    #mengecek kualitas setiap part
    for nama_part, nilai in batch_parts:
        if nama_part == "Boiler":
            if nilai < 8 or nilai > 12:
                jumlah_cacat += 1
        elif nama_part == "Portafilter":
            if nilai < 58 or nilai > 60:
                jumlah_cacat += 1
        elif nama_part == "Steam Wand":
            if nilai < 25 or nilai > 35:
                jumlah_cacat += 1
        elif nama_part == "Pump":
            if nilai < 15 or nilai > 20 :
                jumlah_cacat += 1
        elif nama_part == "Group Head":
            if nilai < 88 or nilai > 96:
                jumlah_cacat += 1
    #menghitung persentase cacat
    persentase_cacat = (jumlah_cacat / total_part) * 100

    #cetak hasil kualitas batch
    print("\nLaporan Kualitas Batch QC Mesin Espresso")
    print("------------------------------------------")
    print(f"Total Part: {total_part}")
    print(f"Jumlah Cacat: {jumlah_cacat}")
    print(f"Persentase Cacat: {round(persentase_cacat, 1)}%")

#progam utama
print("Input data uji kualitas mesin espresso")
print("--------------------------------------")
parts = [
    "Boiler",
    "Portafilter",
    "Steam Wand",
    "Pump",
    "Group Head"
]

batch_parts = []

#input nilai uji
for part in parts:
    nilai = float(input(f"Masukan hasil uji {part}: "))
    batch_parts.append((part, nilai))

#jalankan program
hitung_kualitas_batch(batch_parts)
