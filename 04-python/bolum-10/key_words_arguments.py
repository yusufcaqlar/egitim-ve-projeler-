def full_name(firs_name: str, last_name: str, age: int) -> str: #en sondaki str ifadesi hepsinin str olmasını söyle ama bu komut zorunlu değildir genel olarak bilgi vermek amaçalnır
    return f"Your name is {firs_name}{last_name} and your age {age}"

# sonuc = full_name("Yusuf", "Caglar")
# sonuc = full_name(last_name="Caglar", firs_name="Yusuf")
sonuc = full_name(last_name=" Caglar", firs_name="Yusuf", age= 19)

print(sonuc)
