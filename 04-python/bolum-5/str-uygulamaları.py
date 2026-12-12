title = "Python ile Programlama Dersleri"

print(len(title))
# print(title[0:6])
print(title[:6])
print(title[:-8]) # BÖYLE YAZARSAK -8DEN SONRASI YAZDIRILMAZ BAŞTAN -8'E KADAR YAZDIRIR
print(title[-8:]) # BÖYLE YAZARSAK -8DEN SONRASI YAZDIRILIR
print(title[::-1])

ad = str(input("Lütfen adınızı giriniz: "))
soyad = str(input("Lütfen soyadınızı giriniz: "))
ilk_s = float(input("Lütfen ilk sınav notunuzu giriniz: "))
ikinci_s = float(input("Lütfen ikinci sınav notunuzu giriniz: "))
ort = float((ilk_s + ikinci_s) / 2)

print("{} {} isimli öğrencinin 1.Sınav notu: {} 2.Sınav notu: {} Ortalaması: {}".format(ad,soyad,ilk_s,ikinci_s,ort))
print(f"{ad} {soyad} isimli öğrencinin 1.Sınav notu: {ilk_s} 2.Sınav notu: {ikinci_s} Ortalaması: {ort}")