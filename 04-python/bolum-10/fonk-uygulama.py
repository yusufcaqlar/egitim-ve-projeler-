def kelimeYaz(kelime, sayi):
    return(kelime * sayi)

print(kelimeYaz("yusuf ", 4))

def dirdörtgen(uKenar, kKenar):
    alan = (uKenar * kKenar)
    cevre = (uKenar + kKenar) * 2
    return f"Bu dirdörtgenin alani {alan}, çevre uzunlugu {cevre}"

print(dirdörtgen(5,9))
import random
def yt():
    sec = int(input("Yazi mi Tura mi: 1-Yazi  2-Tura: "))
    # ysec = random.choice([1,2]) #sadece üst ucu seçer
    ysec = random.randint(1,2)
    if (sec == ysec):
        return f"Tutturdun: Senin Secimin {sec}, çikan {ysec}"
    else:
        return f"Tutturamadin: Senin Secimin {sec}, çikan {ysec}"
print(yt())

list = []
def asalsayi(sayi1,sayi2):
    for sayi in range(sayi1, sayi2+1):
        if(sayi > 1):
            for i in range(2, sayi):
                if (sayi % i == 0):
                    break
            else:
                list.append(sayi)
    return list


# print(asalsayi(10,20))

sayilar = range(10,154)
liste = list(sayilar)
print(liste)

def tambolenler(sayi):
    tambolenlerim = []

    for i in range(2, sayi):
        if(sayi % i == 0):
            tambolenlerim.append(i)

    return tambolenlerim

print(tambolenler(30))
