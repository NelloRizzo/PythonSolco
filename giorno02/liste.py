lista_vuota = []

lista_interi = [10, 20, 30, 40, 50]

lista_etereogenea = [1, "ciao", 3.14, True] # lista di elementi di tipo diverso
print(lista_etereogenea)

print(lista_interi[3]) # stampa l'elemento alla posizione 3 della lista (4)

print(f"lista iniziale: {lista_interi}")
lista_interi.append(60) # aggiunge un elemento alla fine della lista
print(f"lista dopo append: {lista_interi}")
lista_interi.insert(3, 100) # aggiunge un elemento alla posizione 3 della lista
print(f"lista dopo insert: {lista_interi}")
lista_interi.remove(30) # rimuove il primo elemento della lista che ha valore 3
print(f"lista dopo remove: {lista_interi}")

print(lista_interi[1:3]) # stampa gli elementi dalla posizione 1 alla posizione 2 della lista (2, 0)
print(lista_interi[1:]) # stampa gli elementi dalla posizione 1 alla fine della lista (2, 0, 4, 5, 6)
print(lista_interi[:3]) # stampa gli elementi dalla posizione 0 alla posizione 2 della lista (1, 2, 0)
print(lista_interi[-2:]) # stampa gli ultimi due elementi della lista (5, 6)

lista_interi.sort() # ordina la lista in ordine crescente
print(lista_interi)
lista_interi.reverse() # inverte la lista
print(lista_interi)

str_list = [ "b", "a", "ab", 
            "A", "BB", "ba", "aa",
            "bb", "c", "e", "è" ,"cé", "c'è","cè", "ce"
           ]
str_list.sort() # ordina la lista in ordine alfabetico
print(str_list)