arabalar = ["Toyota", "Mercedes", "BMW", "Audi", "Honda"] 

print(type(arabalar))
print(len(arabalar))
print(arabalar[0 : 5 : 4])

arabalar[1] = "TOGG"
print(arabalar)
print(arabalar[0:2])

arabalar = arabalar + ["Renault", "Fiat"]
print(arabalar)

arabalar.append("Volvo") # Listeye eleman ekler
print(arabalar)

del arabalar[-1]
print(arabalar)

ogrenci1 = ["Muhammed", "Çağlar", 2007, [90, 95, 100]]
ogrenci2 = ["Enes", "Yilmaz", 2011, [80, 85, 90]]
ogrenci3 = ["Ahmet", "Kar", 2019, [70, 75, 80]]

yaslari = [2026 - ogrenci1[2], 2026 - ogrenci2[2], 2026 - ogrenci3[2]]
print(yaslari)

topn1 = ogrenci1[3][0] + ogrenci1[3][1] + ogrenci1[3][2]
topn2 = ogrenci2[3][0] + ogrenci2[3][1] + ogrenci2[3][2]
topn3 = ogrenci3[3][0] + ogrenci3[3][1] + ogrenci3[3][2]

ort1 = topn1 / 3
ort2 = topn2 / 3
ort3 = topn3 / 3
print(f"1. Öğrencinin Ortalamasi: {ort1} , 2. Öğrencinin Ortalamasi: {ort2} , 3. Öğrencinin Ortalamasi: {ort3}")

