with open("dosyam.txt", "w", encoding="utf-8") as file: 
    file.write("Yusuf Çağlar\n")
    file.write("In Prep: F\n")

with open("dosyam.txt",encoding="utf-8") as file :
    for i in file: 
        print(i, end="")