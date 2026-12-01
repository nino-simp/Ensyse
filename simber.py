nama_part1 = input("Masukan nama part : ")
uji_tekanan_part1 = int(input("Masukan hasil uji tekanan : "))

nama_part2 = input("Masukan nama part : ")
uji_tekanan_part2 = int(input("Masukan hasil uji tekanan : "))

jumlah_part = 2
maksimal_uji_tekanan = 10

persentase_part1 = (uji_tekanan_part1 / maksimal_uji_tekanan) * 100
persentase_part2 = (uji_tekanan_part2 / maksimal_uji_tekanan) * 100

total_skor_uji = uji_tekanan_part1 + uji_tekanan_part2

rata_rata = (total_skor_uji / (maksimal_uji_tekanan * jumlah_part)) * 100

print("\n===Hasil Uji Tekanan Mesin Espresso===")
print(f"{nama_part1} : {persentase_part1} %")
print(f"{nama_part2} : {persentase_part2} %")
print(f"\nTotal skor uji tekanan : {total_skor_uji} bar")
print(f"Rata rata kelayakan : {rata_rata} %")
