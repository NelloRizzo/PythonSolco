numeri = range(1, 101) # range di numeri da 1 a 100

for numero in numeri: # for -> ciclo per ogni elemento della lista generata da range
    if numero % 2 == 0: # if -> condizione
        print(f"{numero} è pari")
    else:
        print(f"{numero} è dispari")
        
numeri_pari = []
for numero in numeri: # for -> ciclo per ogni elemento della lista generata da range
    if numero % 2 == 0: # if -> condizione
        numeri_pari.append(numero) # append -> aggiunge un elemento alla lista

print(f"numeri pari: {numeri_pari}")     

num_pari = [numero for numero in numeri if numero % 2 == 0] # list comprehension -> crea una lista di numeri pari
print(f"numeri pari: {num_pari}")   

nomi = [f"Nome n. {i}" for i in range(1, 11)] # list comprehension -> crea una lista di nomi
print(nomi)

rubrica = [ { "nome": "Marco", "cognome": "Rossi", "eta": 30 },
            { "nome": "Luca", "cognome": "Bianchi", "eta": 25 },
            { "nome": "Giulia", "cognome": "Verdi", "eta": 40 }]
email = [ f"{contatto['nome'][0]}.{contatto['cognome']}@azienda.com" 
         for contatto in rubrica ] # list comprehension -> crea una lista di nomi completi
print(email)

esempio = [{ 
            "nome_completo": f"{contatto['nome']} {contatto['cognome']}", 
            "lunghezza": len(contatto['nome']) + len(contatto['cognome']) }
           for contatto in rubrica ] # list comprehension -> crea una lista di dizionari con nome completo e lunghezza
print(esempio)

signature1 = [x for x in "ciao a tutti" if x != " "]
signature1.sort() # ordina la lista in ordine alfabetico
print(signature1)
signature2 = [x for x in "tuttiaciao" if x != " "]
signature2.sort() # ordina la lista in ordine alfabetico
print(signature2)