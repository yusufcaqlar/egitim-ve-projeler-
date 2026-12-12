
class Product:

    # mwthod
    # attribute, property

    def __init__(self, name, price, isActive):
        self.name = name
        self.price = price
        self.isActive = isActive

    def intro(self): 
        return f"Ürün Adi: {self.name} Ürün Fiyati: {self.price} Stok Durumu: {self.isActive}"

p1 = Product("Samsung s25", 8000, True)
p2 = Product("Iphone 16", 12000, False)

#sonuc = p1.name
#sonuc = p2.price

urunler = [p1,p2]

for i in urunler:
    if i.isActive:
        print(Product.intro())
    else:
        print(f"Ürünün Adi:{i.name} Ürünün Stok Durumu: {i.isActive}")
