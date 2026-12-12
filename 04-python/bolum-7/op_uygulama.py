sayi1 = float(input("Sayi 1'i giriniz: "))
sayi2 = float(input("Sayi 2'i giriniz: "))

sonuc = (sayi1 > sayi2)
print(f"{sayi1} sayisi {sayi2} sayisindan büyük {sonuc}")

sayi = int(input("Sayi giriniz: "))

sonuc = (sayi % 2 == 0)
print(f"sayisi çifttir {sonuc}")

if sayi % 2 == 0 :
    print("Sayi çifttir")

else : 
    print("Sayi tektir")

not1 = float(input("İlk sinav notunu giriniz: "))
not2 = float(input("İkinci sinav notunu giriniz: "))
not3 = float(input("Son sinav notunuzu giriniz: "))

ort = ((not1 + not2 + not3) / 3)

if ort >= 50 :
    print(f"TEBRİKLER SINIFI GEÇTİNİZ {round(ort, 2)}")

else: 
    print(f"Seneye Tekrardan Görüşmek Üzere {round(ort, 2)}")