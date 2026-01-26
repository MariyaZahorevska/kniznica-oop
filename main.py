
class Kniha:
    def __init__(self, nazov, autor, ISBN, rok_vydania):
        self.nazov = nazov
        self.autor = autor
        self.ISBN = ISBN
        self.rok_vydania = rok_vydania
        self.dostupna = True

    def vypozicat(self):
        if self.dostupna:
            self.dostupna =False
    def vratit(self):
        if self.dostupna==False:
            self.dostupna = True

class Kniznica:

    def __init__(self):
        self.zoznam_knih = []

    def pridaj_knihu(self, kniha):
        self.zoznam_knih.append(kniha)

    def vyhladaj_podla_nazvu(self, hladany_nazov):
            hladana_kniha = []
            for kniha in self.zoznam_knih:
                if kniha.nazov == hladany_nazov:
                    hladana_kniha.append(kniha)
            return hladana_kniha

    def vypozicat_knihu(self, isbn):
            for kniha in self.zoznam_knih:
                if kniha.ISBN == isbn:
                    if kniha.dostupna:
                        kniha.vypozicat()
                        print(f"Kniha '{kniha.nazov}' bola vypožičaná.")
                        return
                    else:
                        print(f"Kniha '{kniha.nazov}' je už vypožičaná.")
                        return

    def vratit_knihu(self, isbn):
            for kniha in self.zoznam_knih:
                if kniha.ISBN == isbn:
                    kniha.vratit()
                    print(f"Kniha '{kniha.nazov}' bola vrátená.")
                    return

    def zobraz_dostupne_knihy(self):
        print("Dostupné knihy:")
        for kniha in self.zoznam_knih:
            if kniha.dostupna:
                print(f"{kniha.nazov} od {kniha.autor}, ISBN: {kniha.ISBN}")


k1 = Kniha("Maly princ", "Saint-Exupéry", "12345", 1943)
k2 = Kniha("Harry Potter", "J.K. Rowling", "54321", 1997)
k3 = Kniha("Maly princ", "Iný autor", "67890", 2020)

moja_kniznica = Kniznica()
moja_kniznica.pridaj_knihu(k1)
moja_kniznica.pridaj_knihu(k2)
moja_kniznica.pridaj_knihu(k3)


vysledok = moja_kniznica.vyhladaj_podla_nazvu("Maly princ")
print(vysledok)

moja_kniznica.vypozicat_knihu("12345")
moja_kniznica.vratit_knihu("12345")

moja_kniznica.zobraz_dostupne_knihy()
