batch_parts = [
    ["Boiler", 9],          #tekanan bar
    ["Portafilter", 59],    #diameter mm
    ["Steam Wand", 28],     #laju uap ml/detik
    ["Pump", 16],           #tekanan pompa bar
    ["Group Head", 90]      #suhu C
]

print("Hasil Pemeriksaan QC Batch Mesin Espresso")
print("-----------------------------------------")

i = 0
while i < len(batch_parts):
    part, hasil = batch_parts[i]

    if part == "Boiler":
        if 8 <= hasil <= 10:
            print(f"{part}: Lolos QC ({hasil} bar)")
        else:
            print(f"{part}: Tidak Lolos QC ({hasil} bar)")
    elif part == "Portafilter":
        if hasil == 58:
            print(f"{part}: Lolos QC ({hasil} mm)")
        else:
            print(f"{part}: Tidak Lolos QC ({hasil} mm)")
    elif part == "Steam Wand":
        if 25 <= hasil <= 35:
            print(f"{part}: Lolos QC ({hasil} ml/detik)")
        else:
            print(f"{part}: Tidak Lolos QC ({hasil} ml/detik)")
    elif part == "Pump":
        if 9 <= hasil <= 15:
            print(f"{part}: Lolos QC ({hasil} bar)")
        else:
            print(f"{part}: Tidak Lolos QC ({hasil} bar)")
    elif part == "Group Head":
        if 88 <= hasil <= 96:
            print(f"{part}: Lolos QC ({hasil} C)")
        else:
            print(f"{part}: Tidak Lolos QC ({hasil} C)")
    i += 1