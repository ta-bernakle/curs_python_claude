numero = int(input("Introdueix un nombre enter positiu: "))

if numero <= 0:
    print("Error: el nombre ha de ser positiu.")
else:
    multiplicacio_parells = 1
    quantitat_senars = 0
    
    i= 1
    while i <= numero:
        if i % 2 == 0:   # és parell?
            multiplicacio_parells = multiplicacio_parells * i
        else:             # és senar
            quantitat_senars = quantitat_senars + 1
        i = i + 1

    print("Multiplicació dels parells:", multiplicacio_parells)
    print("Quantitat de senars:", quantitat_senars)