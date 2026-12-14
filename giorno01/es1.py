# Esercizio 1 - Calcolo del totale di una fattura

# Chiediamo all'utente il prezzo del prodotto
prezzo = float(input("Inserisci il prezzo del prodotto: "))

# Chiediamo all'utente la quantita
quantita = int(input("Inserisci la quantita: "))

# Calcoliamo il totale
totale = prezzo * quantita

# Stampiamo il totale
print(f"Il totale e: {totale:.2f} euro")
