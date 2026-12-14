nome = "Nello"
giorno = 23
saldo = 10.345678896462562525

print(type(nome))
print(type(giorno))
print(type(saldo))

frase = f"Il tuo nome è {nome} e oggi è il {giorno} ottobre" # interpolazione di stringhe

print(f"Il nome è {nome}")

print(frase)

c1 = 10 > 5 # maggiore -> True
c2 = 10 < 5 # minore -> False
c3 = 10 >= 5 # maggiore oppure uguale -> True
c4 = 10 <= 5 # minore oppure uguale -> False
c5 = 5 == 5 # uguaglianza -> True
c6 = 5 <= 5 # True
c7 = 5 >= 5 # True
c8 = 5 != 5 # diversità -> False

if c1:
    print("10 è maggiore di 5")

if c2:
    print("10 è minore di 5")

if c2 == True:
    print("10 è minore di 5")
    
if c1 and c2: # se c1 è vero e anche c2 è vero allora eseguo il blocco di codice
    print("10 è maggiore di 5 e minore di 5")
elif c1 or c2: # se c1 è vero oppure c2 è vero allora eseguo il blocco di codice
    print("10 è maggiore di 5 oppure minore di 5")
elif c1 and not c2: # se c1 è vero e c2 è falso allora eseguo il blocco di codice
    print("10 è maggiore di 5 e non è minore di 5")
else:
    print("10 è maggiore di 5 oppure minore di 5")

if c1 or c2: # se c1 è vero oppure c2 è vero allora eseguo il blocco di codice
    print("10 è maggiore di 5 oppure minore di 5")
    
if not c2: # se c2 è falso allora eseguo il blocco di codice
    print("10 non è minore di 5")