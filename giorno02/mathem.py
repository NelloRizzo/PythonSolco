a = 1 # = -> operatore di assegnazione
# =
#   valuta l'espressione a destra 
#   e assegna il risultato alla variabile a sinistra
b = a + 1

a += 1 # a = a + 1

print(a)
print(b)

i = 0
while i < 10: # while -> ciclo finché la condizione è vera
    pari = i % 2 == 0 # parità -> True se i è pari, False se i è dispari
    if pari:
        print(f"{i} è pari")
    else:
        print(f"{i} è dispari")
    i += 1 # incremento di i di 1