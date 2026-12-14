citta = [
    {"nome": "Roma", "popolazione": 2873000, 
     "superficie": 1285, "coord": None},
    {"nome": "Milano", "popolazione": 1366180,
     "superficie": 181, "coord": (42,30)},
    {"stato": "Italia", "inno": "Fratelli d'Italia"}
]

print(citta[0]["nome"]) # stampa il nome della prima città
print(citta[1]["coord"]) # stampa le coordinate della seconda città
long,lat = citta[1]["coord"] # unpacking della tupla in variabili
print(long)