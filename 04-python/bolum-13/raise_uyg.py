
# def faktoriel(x):
#     x = int(x)

#     if x < 0:
#         raise ValueError("Negatif sayilarin faktoriyeli hesaplanamaz.")

#     sonuc = 1

#     for i in range(1, x + 1):
#         sonuc *= i
#     return sonuc

# for i in [3,5,90, "20b", "22k", 56]:
#     try:
#         print(f"Bu sayinin faki. {faktoriel(i)}")

#     except ValueError as e:
#         print(e)
#         continue

parola = input("Parola giriniz: ")

karakter = list(parola)

def parolakontrol(parola):
    turk = ["ç", "ğ", "ı", "ö", "ş", "ü"]
    for i in karakter:
        if i in turk:
            raise ValueError("Parolada türkçe karakterler kullanilmamalidir.")


try:
    parolakontrol(parola)
except ValueError as e:
    print(e)
