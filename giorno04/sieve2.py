max = 100

primes = [True] * (max + 1)

print(primes)

## elenco dei numeri primi
# primes = [] # inizialmente è un elenco vuoto

# riempie l'elenco di tutti i numeri da 0 a n (per comodità partiamo da 0)
# for n in range(0, max + 1):
#    # inizialmente sono tutti primi
#    primes.append(True)
# print(primes)

# primes[0] = False # lo 0 non è un numero primo
# primes[1] = False # l'1 non è un numero primo

primes[0] = primes[1] = False

print(primes)

for i in range(2, max + 1):
    # se nella posizione i c'è un numero primo
    if primes[i] == True:  # la parte == True è pleonastica
        # allora tutti i multipli di i non sono primi
        for j in range(2 * i, max + 1, i):
            primes[j] = False

print(primes)

for idx, p in enumerate(primes):
    print(f"Numero {idx} -> primo: {p}")
