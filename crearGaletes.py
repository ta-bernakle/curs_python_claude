class Galeta:
    def __init__(self, sabor, mida):
        self.sabor = sabor
        self.mida = mida
    
    def descripcio(self):
        return f"Soc una galeta de {self.sabor} i faig {self.mida}cm"

# ARA L'USUARI INTERVÉ:
print("Quina galeta vols fer?")
sabor_usuari = input("Introdueix el sabor: ")
mida_usuari = int(input("Introdueix la mida: "))

# Creem la galeta AMB LES DADES DE L'USUARI
galeta_personalitzada = Galeta(sabor_usuari, mida_usuari)

# Mostrem el resultat
print(galeta_personalitzada.descripcio())
