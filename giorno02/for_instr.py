lista = ["a", "b", "c", "d", "e"]

for item in lista: # for -> ciclo per ogni elemento della lista
    print(item)
    
rubrica = [ {"nome": "Nello", "cognome": "Rossi", "eta": 30},
            {"nome": "Mario", "cognome": "Bianchi", "eta": 25},
            {"nome": "Luca", "cognome": "Verdi", "eta": 40}
            ]
for contatto in rubrica: # for -> ciclo per ogni elemento della lista di dizionari
    if contatto["eta"] >= 30: # if -> condizione
        print(f"{contatto['nome']} {contatto['cognome']} ha più di 30 anni")
    
for i in range(10, 100, 10): # for -> ciclo per ogni elemento della lista generata da range
    print(i)
    
for index, item in enumerate(rubrica): # for -> ciclo per ogni elemento della lista con indice
    print(f"indice: {index}, elemento: {item}")
    
for index, item in enumerate(lista):
    if index % 2 == 0: # if -> condizione
        print(f"indice pari: {index}, elemento: {item}")
    else:
        print(f"indice dispari: {index}, elemento: {item}")
        
stringa = "Ciao mondo"
for char in stringa: # for -> ciclo per ogni carattere della stringa
    print(char)
