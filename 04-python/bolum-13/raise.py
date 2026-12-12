
def renklendir(text, renk):
    renkler = "mavi", "beyaz",  "kırmızı", "sarı", "yeşil"

    if renk not in renkler:
        raise ValueError(f"Geçersiz renk: {renk}. Geçerli renkler")

    elif type(text) != str:
        raise TypeError(f"Geçersiz tip: {type(text)}. Geçerli tipler: str")

    elif type(renk) != str:
        raise TypeError(f"Geçersiz tip: {type(renk)}. Geçerli tipler: str")

 