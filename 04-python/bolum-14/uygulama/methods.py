import db 

urunK = db.urunler


def urun_ekle(urunAdi, fiyat):
    urunK.append({
        "id" : len(db.urunler) + 1,
        "Isim " : urunAdi,
        "Fiyat " : fiyat
    })

    # urunK.append()
    # return urunK

def urunGuncelle(id, isim, yeniFiyat):
    for i in urunK:

        if i["id"] == id:
            i["Isim "] = isim
            i["Fiyat "] = yeniFiyat
            return urunK
    else:
        return f"{isim} urunu bulunamadi."

def urunleriGetir(urun):
    return urun
    # for i in urun:
    #     return f"{i['Isim ']} urunun fiyati {i['Fiyat ']} TL'dir"

