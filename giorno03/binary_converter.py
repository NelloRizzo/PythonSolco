"""
    Lo script chiede all'utente un numero in base decimale
    poi lo converte in cifre binarie
    Es: 
        Quale numero convertire? 12
        Il numero 12 in cifre binarie è 1100
"""

number = int(input("Quale numero convertire? "))
result = "" # all'inizio non ci sono cifre

conv = number # una variabile di appoggio da modificare durante la conversione

# la conversione avviene 
# dividendo il numero per 2 
while conv > 0:
    # e aggiungendo il resto della divisione al risultato
    remainder = conv % 2        
    # poi si prende il risultato della divisione
    result = str(remainder) + result
    # e si prosegue fino a che questo non sia 0
    conv //=2
print(f"Il numero {number} in binario diventa b{result}")