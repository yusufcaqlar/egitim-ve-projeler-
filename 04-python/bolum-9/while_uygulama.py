bas = int(input("Baslangic değerini giriniz: "))
son = int(input("Son değerini giriniz: "))

i = 0

while (bas < son):
    if (bas % 2 == 0):
        print(bas)
    bas += 1
    
i = 99

while ((i - 1) >= 1):
    print(i)
    i-= 1

i = 100

while (i > 0):
    print(i)
    i -= 1

i = 0
sayilar = []

while (i < 5):
    sayi = int(input("Sayi Giriniz: "))
    sayilar.append(sayi)
    i += 1

sayilar.sort()
print(sayilar)

giriş = input("Giriş yapınız")

while (giriş == " "):
    print("Tekrardan Giriş Yapınız:")
