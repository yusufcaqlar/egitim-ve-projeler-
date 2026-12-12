kursAdi = "Btk Akademi Python ile Proglamlama Dersleri"
website = "https://www.btkakademi.gov.tr"

deneme = ' Btk Akademi '

print(deneme.strip())
print(kursAdi.lower())
print(website.count("."))
print(website.startswith("https"))
print(website.endswith("tr"))
print(kursAdi.isprintable()) #Tüm karakterler yazdırılabilir mi? True veya False döndürür
print(kursAdi.isnumeric()) #Tüm karakterler sayısal mı? True veya False döndürür
print(kursAdi.isalpha()) #Tüm karakterler harf mi? True veya False döndürür

print(kursAdi.replace(" ","-"))
print(kursAdi.replace("Python","ReactJs"))
print(website.find("www"))
print(kursAdi.split())





