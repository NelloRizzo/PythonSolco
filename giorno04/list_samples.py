list = ["Pippo", "Pluto", "Paperino", "Archimede", "Topolino", "Basettoni", "Paperone"]

for n in list:
    print(n)

for i, n in enumerate(list):
    print(f"Indice {i} -> Nome: {n}")

print("Stampa degli elementi di posizione pari")
for i, n in enumerate(list):
    if i % 2 == 0:
        print(f"Indice {i} -> Nome: {n}")

print("Stampa degli elementi di posizione pari")
# altra = [f"Estratto: {nome} ({idx})" for idx, nome in enumerate(list) if idx % 2 == 0]
altra = [{"id": idx, "nome": nome} for idx, nome in enumerate(list) if idx % 2 == 0]
for n in altra:
    print(n)

nomi_p = [n.upper() for n in list if n[0] == "P"]
print(nomi_p)
