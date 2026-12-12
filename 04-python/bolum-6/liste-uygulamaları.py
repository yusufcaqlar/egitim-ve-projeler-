musteri = ["sadikturan", "yusufcaglar", "enescaglar", "rayancaglar"]
ucret = [12000, 38000, 8000, 150000]

musteri.append("SadikTuran")
ucret.append(50000)

musteri.pop()
ucret.pop()

print(f"{musteri[0]} isimli kullanicinin ödeyeceği {ucret[0]} tldir")
print(f"{musteri[0]} isimli kullanicinin ödeyeceği {ucret[0] + ucret[2]} tldir")
print(f"{musteri[1]} isimli kullanicinin ödeyeceği {ucret[1]} tldir")
print(f"{musteri[2]} isimli kullanicinin ödeyeceği {ucret[2]} tldir")
print(f"{musteri[3]} isimli kullanicinin ödeyeceği {ucret[3]} tldir")

alf = musteri.sort()
azalan = ucret.sort(reverse=True) #Burda liste döndürmediğimiz için çıktıda NONE çıktısı görürüz
print(azalan)
print(alf)

musteri.sort()
ucret.sort()
ucret.reverse()
print(musteri)
print(ucret)

min = min(ucret)
print(min)

sayi = musteri.count("sadikturan")
print(sayi)
sil = musteri.remove("rayancaglar")
print(sil)

tum_sil = musteri.clear()
tum_sil2 = ucret.clear()
print(tum_sil)
print(tum_sil2)

isim = str(input("Lütfen İsiminizi Giriniz: "))
ücret = float(input("Aldiğiniz Eşyanin Ücretini Giriniz:  "))

musteri.append(isim)
ucret.append(ücret)

print(musteri)
print(ucret)

