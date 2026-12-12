def toplam():
    return 20 + 10

sonuc = toplam


def yil():
    import datetime
    return datetime.datetime.now().year

def saat():
    import datetime
    return datetime.datetime.now().hour

def yasHesapla():
    return yil() - 2007

print(yasHesapla())    

def selamlama():
    if(saat() < 12):
        return "Günaydin"
    else: 
        return "Merhaba"

print(selamlama())
