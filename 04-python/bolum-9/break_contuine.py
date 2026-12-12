isim = "Muhammed Yusuf Çağlar"

for harf in isim:
    if (harf == "Y"):
        break
    print(harf)


i = 0

while (i < 5):
    i += 1
    if(i == 3 ):
        continue
    print(i)


i = 0
toplam = 0

while (i <= 100):
    i += 1
    if(i % 2 == 1):
        continue
    toplam = toplam + i 

print(toplam)
    

