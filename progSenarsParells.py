numero = int(input("Posa un número positiu: "))

if numero <= 0:
    print("Error: ha de ser positiu")
else:
    suma_senars = 0
    quantitat_parells = 0
    
    i = 1
    while i <= numero:
        if i % 2 == 1:   # és senar?
            suma_senars = suma_senars + i
        else:             # és parell
            quantitat_parells = quantitat_parells + 1
        i = i + 1
    
    print("Suma dels senars:", suma_senars)
    print("Quantitat de parells:", quantitat_parells)