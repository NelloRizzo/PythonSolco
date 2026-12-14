"""
    Si chieda un numero 'n' all'utente 
    quindi si chieda un numero 'f'
    e si conti il numero totale di multipli di 'n' contando da 1 fino a 'f'
"""
n = int(input("n: "))
f = int(input("f: "))

conta = 1 # serve a contare da 1 fino a f
multipli = 0 # totale dei multipli trovati
while conta <= f: # loop da 1 fino a f compreso
    if conta % n == 0: # ho trovato un multiplo di n
        multipli += 1 # quindi aggiorno il totale dei multipli trovati
    conta += 1 # vado avanti nel loop
        
print(f"Il numero totale di multipli di {n} contando da 1 fino a {f} è {multipli}")

# versione più concisa con il ciclo for
multipli = 0
for conta in range(1, f + 1): # range crea una enumerazione da 1 fino a f 
    # range esclude il limite superiore ecco perché uso f + 1 (così includo anche f nel range)
    # ad ogni iterazione conta viene valorizzato con il valore successivo dell'enumerazione
    if conta % n == 0: # ho trovato un multiplo di n
        multipli += 1 # quindi aggiorno il totale dei multipli trovati
print(f"(VARIANTE CON for) > Il numero totale di multipli di {n} contando da 1 fino a {f} è {multipli}")
    