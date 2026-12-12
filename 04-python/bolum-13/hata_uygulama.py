liste = ["1", "3", "5", "20b", "abc", "10a", "60"]

# for i in liste:
#     try:
#         print(int(i))
#     except ValueError:
#         # print(f"{i} sayiya cevrilemez.")
#         continue

# while True:
#     sayi = input("Bir sayi giriniz: ")
#     if(sayi == "q"):
#         print("Acil Cikis")
#         break
#     try:
#         print(int(sayi))

#     except (TypeError, ValueError):
#         print("Lütfen sayi giriniz.")
    
urun = {"urunAdi" : "Samsung S25",
        "urunFiyati" : "8000"}

def get(liste, key):
    try:
        return liste[key]
    except KeyError:
        return f"{key} keyi bulunamadi."

sonuc = get(urun, "urunAdi")
print(sonuc)