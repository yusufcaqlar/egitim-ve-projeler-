import module

sonuc = module.sayi
sonuc = module.urun
sonuc = module.urun["urunFiyati"]
sonuc = module.topla(10,20)
print(sonuc)

import module as m


from module import sayilar, topla, urun

sonuc = sayilar
sonuc = topla
sonuc = urun

from module import *  # Tüm modül içeriğini import eder.

