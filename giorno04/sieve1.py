"""
Si predispone un elenco ordinato di tutti i numeri naturali a partire da 2 fino ad n
e si cancellano dall'elenco tutti i multipli di 2 escluso 2 stesso.
Si prende poi il primo numero non cancellato maggiore di 2 e si cancellano tutti i suoi multipli
eccetto lui stesso.
In seguito si ripete questa operazione con i successivi numeri non cancellati maggiori di 2,
in ordine crescente, fino a quando se ne trova uno che non presenta multipli tra i numeri rimasti
nell'elenco.
I numeri che restano nell'elenco sono i numeri primi minori o uguali a n.

L'algoritmo prende il nome dal fatto che, applicandolo, si procede come se si utilizzassero
dei setacci a maglie via via più larghe: il primo lascia passare solo i numeri non multipli di 2,
il secondo solo i non multipli di 3, e così via.
"""

# approccio immediato, SENZA PARTICOLARI considerazioni su linguaggio e strutture

# numero massimo
max = 100000
# elenco dei numeri primi
primes = [] # inizialmente è un elenco vuoto

# riempie l'elenco di tutti i numeri da 0 a n (per comodità partiamo da 0)
for n in range(0, max + 1):
    # inizialmente sono tutti primi
    primes.append(True)

# applica il crivello
for n in range(2, max + 1): # partiamo da 2 perché 0 e 1 non vengono considerati
    if primes[n]: # se il numero è primo
        for i in range(n + n, max + 1, n): # i suoi multipli non sono primi
            primes[i] = False

# stampa i numeri primi
for n in range(2, max + 1):
    if primes[n]:
        print(n)
