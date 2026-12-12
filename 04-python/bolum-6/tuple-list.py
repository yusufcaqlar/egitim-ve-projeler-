my_list = [1,2,3]
my_tuple = (1,2,3)

print(type(my_list))
print(type(my_tuple)) #değiştirilemez

my_list[0] = 2
# my_tuple[0] = 2

my_list.append(3)
sonuc = my_tuple.count(1)

print(sonuc)



