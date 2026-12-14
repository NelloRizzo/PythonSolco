"""
    Lo script chiede all'utente un numero in base decimale
    poi gli consente di scegliere se convertire in 
    binario, ottale oppure esadecimale
    
    Es: 
        Quale numero convertire? 12
        In quale base (1. binario, 2. ottale, 3. esadecimale)? 2
        Il numero 12 in cifre ottali è o14
        Quale numero convertire? 12
        In quale base (1. binario, 2. ottale, 3. esadecimale)? 3
        Il numero 12 in cifre ottali è hC
"""

ciphers = "0123456789ABCDEF" # le cifre dei numeri (binario prende le prime 2, ottale le prime 8, esadecimale tutte)

while True: # guardia per leggere solo numeri non negativi
    number = int(input("Quale numero convertire? "))
    if (number >= 0): # se il numero è positivo salta la guardia
        break
    print("Non sono ammessi numeri negativi")

while True: # guardia per leggere solo 1, 2 oppure 3
    base = int(input("In quale base (1. binario, 2. ottale, 3. esadecimale)? "))
    if base == 1 or base == 2 or base == 3: # se l'input è corretto salta la guardia
        break
    print("Devi digitare 1, 2 oppure 3")

if base == 1: # scelta decimale
    base = 2 # base è 2
    prefix = 'b' # prefisso per il binario è 'b'
elif base == 2:
    base = 8
    prefix = 'o'
else:
    base = 16
    prefix = 'h'

temp = number # uso una variabile di appoggio per i calcoli
result = "" # la stringa risultante
while temp > 0: # quando il numero è diverso da 0
    remainder = temp % base # prendo il resto
    result = ciphers[remainder] + result # prendo la cifra e la inserisce nel risultato
    temp //= base # passa alla cifra successiva
print(f"Il numero {number} in base {base} è {prefix}{result}")
    
