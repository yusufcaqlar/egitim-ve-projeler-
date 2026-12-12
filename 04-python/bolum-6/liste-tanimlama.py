yazilim_dilleri = ["Python", "Java", "C++", "JavaScript"]

result = yazilim_dilleri
result = type(result) 
result = yazilim_dilleri[0:2]
result = yazilim_dilleri[::-1]
result = len(yazilim_dilleri)
result = yazilim_dilleri[-3:-1]
result = yazilim_dilleri[-3:]

#güncelleme 

yazilim_dilleri[-3] = "C#"
result = yazilim_dilleri
result = result + ["php", "Go"]

result = "Python" in yazilim_dilleri
result = "c" in yazilim_dilleri

del yazilim_dilleri[1]

print(result)
print(yazilim_dilleri)