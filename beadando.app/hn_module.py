import math

def hn_sajat_fuggveny(szoveg):
    return szoveg.upper()

class HNOSZTALY:
    def __init__(self, nev):
        self.nev = nev
    def hn_kiir(self):
        return f"Üdv, {self.nev}!"

def hn_fajl_mentes(szoveg, filename="adatok.txt"):
    with open(filename, "w", encoding="utf-8") as f:
        f.write(szoveg)
    return "Fájl mentve."

def hn_fajl_beolvas(filename="adatok.txt"):
    try:
        with open(filename, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return "Nincs ilyen fájl."

def math_peldak():
    a = math.sqrt(16)
    b = math.pow(2, 5)
    c = math.factorial(5)
    return a, b, c
