isim = "Muhammed Yusuf Çağlar".split() #str to list

print(type(isim))
print(isim)
print(isim[1])

sayilar = [1, 2, 3, 4, 5]
isimler = ["Muhammed", "Yusuf", "Çağlar"]

print(type(sayilar))
print(type(sayilar[0]))

print(type(isimler))
print(type(isimler[0]))

ogrenciler = [["Muhammed", "Çağlar", 90, 95, 95], ["Yusuf", "Karaca", 80, 85, 90]]

print("İsim {} Soyisim {} Not1 {} Not2 {} Not3 {}".format(ogrenciler[0][0], ogrenciler[0][1], ogrenciler[0][2], ogrenciler[0][3], ogrenciler[0][4]))

ortalama = (ogrenciler[0][2] + ogrenciler[0][3] + ogrenciler[0][4]) / 3 
print(f"Ortalama: {ortalama}")

print(ogrenciler[0][0])
print(ogrenciler[1][4]) 
