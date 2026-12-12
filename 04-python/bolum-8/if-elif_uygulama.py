tip = int(input("Lütfen aracınızın yakıt tipini giriniz: 1-Benzin 2-Dizel 3-Lpg  "))

benzinFiyat = 39.35
dizelFiyat = 41.71
lpgFiyat = 20.28

toplamYakitTuketimi = 0
ortalamaYakitTuketimi = float(input("100 km'deki ortalama yakit tüketimi:   "))
gidilecekYol = float(input("Gidilen Mesafe: "))

toplamYakitTuketimi = gidilecekYol * (ortalamaYakitTuketimi / 100)

if (tip == 1): 
    toplamYakitTuketimi = benzinFiyat * toplamYakitTuketimi

elif(tip == 2):
    toplamYakitTuketimi = benzinFiyat * toplamYakitTuketimi

elif(tip == 3):
    toplamYakitTuketimi = benzinFiyat * toplamYakitTuketimi

else :
    print("Bilader senin araban elektrikliyse git yapay zekaya sor")

print(toplamYakitTuketimi)

sinav1 = float(input("İlk sinav notunuzu giriniz:   "))
sinav2 = float(input("İkinci sinav notunuzu giriniz:    "))
sozlu = float(input("Sozlu notunuzu giriniz:    "))
final = (sinav1 + sinav2 + sozlu) / 3

if((final > 0) and (final <= 24)):
    print("Değerlendirme notunuz 0dir")

elif((final >= 25) and (final <= 44)):
    print("Değerlendirme notunuz 1dir")

elif((final >= 45) and (final <= 54)):
    print("Değerlendirme notunuz 2dir")

elif((final >= 55) and (final <= 69)):
    print("Değerlendirme notunuz 3dir")

elif((final >= 70) and (final <= 84)):
    print("Değerlendirme notunuz 4dir")

elif((final >= 85) and (final <= 100)):
    print("Değerlendirme notunuz 5dir")

else:
    print("Notunuzu görünteleyemiyoruz")

