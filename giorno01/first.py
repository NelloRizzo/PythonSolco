nome_cognome = input("Inserisci il tuo nome e cognome: ")

print("Ciao, " + nome_cognome + "! Benvenuto al corso di Python.")

a, b, c = 5, 10, 15

print("I valori delle variabili sono:")

a, b = b, a

print("a =", a)
print("b =", b)
print("c =", c)

x = 20 # Global scoping: questa x è locale al blocco di codice principale
if x > 5:
    y = x * 2
else:
    y = x + 2
print("Il valore di y è:", y)

def funzione_di_esempio():
    def funzione_interna():
        x = 5 # Enclosing scoping: questa x è locale alla funzione interna
        print("Il valore di x all'interno della funzione interna è:", x)

    x = 10 # Local scoping: questa x è locale alla funzione
    print("Il valore di x all'interno della funzione è:", x)
    funzione_interna() # Chiamata alla funzione interna
    
    
print("Il valore di x all'esterno della funzione è:", x)
funzione_di_esempio()