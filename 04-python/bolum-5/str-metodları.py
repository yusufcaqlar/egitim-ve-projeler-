msj = "Benim Adım Muhammed Yusuf Çağlar ve kısaltılmış hali MYÇ dir"

# sonuc = msj.upper()
# sonuc = msj.lower()
# sonuc  = msj.title() TÜM KELİMELERİN BAŞINDAKİ HARFLERİ BÜYÜK YAZAR
# sonuc = msj.capitalize() SADECE CÜMLENİN BAŞINDAKİ HARFİ BÜYÜK YAZAR

# sonuc = msj.isupper()  
# sonuc = msj.islower()
# Harflerin hepsinin küçük mü büyük mü olduğunu kontrol eder. True veya False döndürür.

# sonuc = msj.strip()  BAŞTAKİ VE SONDAKİ BOŞLUKLARI TEMİZLER

# sonuc = msj.split()  CÜMLEYİ KELİMELERE AYIRIR VE LİSTE HALİNDE YAZDIRIR  // EĞER PARANTEZ İÇİNE BİR PARAMETRE VERİRSE O KELİMEDEN SONRAYI AYIRIR
sonuc = msj.startswith("Benim")  # CÜMLE BU KELİME İLE BAŞLIYOR MU? TRUE VEYA FALSE DÖNDÜRÜR
sonuc = msj.endswith("dir")  # CÜMLE BU KELİME İLE BİTİYOR MU? TRUE VEYA FALSE DÖNDÜRÜR

sonuc = msj.replace("Muhammed Yusuf Çağlar", "MYÇ")  


print(sonuc)