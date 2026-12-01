nama_part = input("Masukan nama part : ")
uji_tekanan = int(input("Masukan hasil uji tekanan : "))
standar_min = 8
standar_max = 10

if standar_min <= uji_tekanan and uji_tekanan <= standar_max:
    hasil_qc = "Part lolos QC"
else:
    hasil_qc = "Part tidak lolos QC"

print("\n===Hasil Uji Tekanan Mesin Espresso===")
print(f"Nama part : {nama_part}")
print(f"Hasil uji tekanan : {uji_tekanan} bar")
print(f"Hasil QC : {hasil_qc}")