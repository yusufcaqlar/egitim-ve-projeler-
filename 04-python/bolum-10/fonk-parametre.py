def selamlama(isim):
    return  " Selamün Aleyküm " + isim

print(selamlama("Yusuf"))

def toplam(sayi1, sayi2):
    return sayi1 + sayi2

print(toplam(10, 20))

def yasHesap(dogumYili): 
    return 2026 - dogumYili

def emeklilik(dogumYili, isim):
    yas = yasHesap(dogumYili)

    kalanSure = 65 - yas

    if kalanSure > 0 :
        return f"{isim}, emekliliğinize {kalanSure} yil kaldi"
    else: 
        return f"{isim}, siz {abs(kalanSure)} yil önce emekli oldunuz"

print(emeklilik(1983,"yusuf"))
print(emeklilik(1943,"yusuf"))


