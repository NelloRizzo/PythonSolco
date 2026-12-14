"""
Guess The Number - v.1

La macchina sceglie un numero casuale compreso tra 1 e 1000 e l'utente ha a disposizione 10 tentativi per indovinarlo.
Ad ogni tentativo la macchina comunica se il numero proposto dall'utente è maggiore o minore del numero da indovinare.
Ad ogni tentativo sbagliato il programma comunica l'intervallo in cui il numero da indovinare si trova.
"""

import random as rnd # importa la libreria di sistema che si chiama 'random' chiamandola, IN QUESTO SCRIPT, 'rnd'
from random import randint # recupera solo la funzionalità randint dalla libreria random
from random import randint as intrnd # come sopra solo che randint sarà chiamata intrnd all'interno di questo script

# il computer "pensa" ad un numero <casuale> compreso tra 1 e 1000
target = rnd.randint(1, 1000) # genera un numero 'pseudo-casuale' interno all'intervallo chiuso [1,1000]
# target = randint(1, 1000)
# target = intrnd(1, 1000)
print(f"Ho pensato al numero {target}")
# il computer DEVE ricordare il numero di tentativi effettuati
attempts = 0 # inizialmente l'utente ha fatto 0 tentativi

# hints: un intervallo [min,max] che cambia all'occorrenza
min = 1 # inizialmente il range è 1..1000
max = 1000

# INIZIO:
# qui ci torno solo se il numero di tentativi effettuati è minore di 10, cioè:
# quando il numero di tentativi è minore di 10 allora esegui il codice sottostante
# detta alla inglese diventa:
# while attempts less than 10 do it:
# detta in Python diventa:
while attempts < 10:
    # propone all'utente un tentativo e suggerisce il range:
    print(f"Finora hai eseguito {attempts} tentativi - Range: [{min}..{max}]")
    # l'utente digita il proprio numero
    answer = input("Scrivi il tuo numero: ") # legge la SEQUENZA DI CARATTERI digitata dall'utente -> str
    # > il numero a noi serve come intero
    number = int(answer) # prende il number come str, lo trasforma in int e lo memorizza in number
    # > avrei potuto scrivere direttamente:
    # > number = int(input("Scrivi il tuo numero: ")) # prima fa input() e poi svolge int()

    # si incrementa il numero di tentativi effettuati
    # = operatore di assegnazione: left value = right value 
    # l'operatore VALUTA un'espressione alla sua destra (right value)
    # e SCRIVE il risultato nel contenitore che sta alla sua sinistra (left value)
    attempts = attempts + 1 # leggo attempts, aggiungo 1 e memorizzo il risultato in attempts
    # in forma abbreviata: attempts += 1

    # calcolo la "distanza" del numero rispetto al target
    dist = abs(number - target) # valore assoluto della distanza
    dist_abs = 10 * (dist // 10) # distanza con l'ultima decimale a 0
    
    # viene fatto un controllo sul numero digitato
    # > devo controllare se il numero digitato è minore di target
    if number < target:
        # faccio qualcosa
        # pass # pass significa che al momento segno la necessità di fare qualcosa ma non lo specifico
        message = "Troppo basso"
        # ho ricevuto un numero più basso
        # cambia il minimo? cambia solo se il numero è maggiore del minimo trovato finora
        if number > min:
            min = number
    # > oppure se è maggiore
    elif number > target:
        message = "Troppo alto"
        if number < max: # cambiando ciò che c'è da cambiare il ragionamento è lo stesso di riga 55
            max = number
    # > oppure se è uguale 
    else: 
        # se il numero è stato indovinato
        # si comunica la vittoria
        message = f"Hai indovinato usando {attempts} tentativi"
        print(message)
        break # interrompe immediatamente il while

    # viene proposta una risposta adeguata
    print(f"{message} - Distanza: ~{dist_abs}")
    
    if dist > 100:
        print("Acqua")
    elif dist > 50:
        print("Focherello")
    elif dist > 15:
        print("Fuoco")
    else:
        print("Fuochissimo")

    # e si torna al punto INIZIO:
# quando la condizione del while è False possiamo aggiungere al while un else:
else:
    print(f"Hai perso, il numero da indovinare era {target}")
    
# alla fine si comunica il risultato del gioco
print("Fine della partita")