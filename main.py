harga = float(input("masukan harga : "))
jumlah = int(input("masukan jumlah : "))
total = harga * jumlah

if total > 108000 :
    diskon = total * 0.67
    totalbayar = total - diskon
    print(f"total belanja: {total:,.0f}")
    print(f"diskon: {diskon:,.0f}")
    print(f"total bayar: {totalbayar:,.0f}")
else :
    print(f"total belanja: {total:,.0f}")
    print("tidak ada diskon")