import random
from datetime import date, timedelta

random.seed(123)  # risultati ripetibili: importante per la demo!

N = 5_000

cognomi = [
    "Rossi",
    "Bianchi",
    "Verdi",
    "Neri",
    "Gialli",
    "Russo",
    "Ferrari",
    "Esposito",
    "Romano",
    "Colombo",
    "Ricci",
    "Marino",
    "Greco",
    "Bruno",
    "Gallo",
    "Conti",
    "De Luca",
    "Mancini",
    "Costa",
    "Giordano",
    "Rizzo",
    "Lombardi",
    "Moretti",
]
nomi = [
    "Mario",
    "Laura",
    "Giuseppe",
    "Anna",
    "Paolo",
    "Francesca",
    "Luca",
    "Chiara",
    "Marco",
    "Sara",
    "Andrea",
    "Elena",
    "Matteo",
    "Giulia",
    "Davide",
    "Martina",
]

citta_regioni = [
    ("Roma", "Lazio"),
    ("Milano", "Lombardia"),
    ("Torino", "Piemonte"),
    ("Napoli", "Campania"),
    ("Bologna", "Emilia-Romagna"),
    ("Firenze", "Toscana"),
    ("Palermo", "Sicilia"),
    ("Genova", "Liguria"),
    ("Bari", "Puglia"),
    ("Venezia", "Veneto"),
    ("Cagliari", "Sardegna"),
    ("Trieste", "Friuli-Venezia Giulia"),
]
settori = ["Manifattura", "Servizi", "Commercio", "Tech", "Agricoltura"]

data_inizio = date(2015, 1, 1)

db = []

for i in range(1, N + 1):
    cognome = random.choice(cognomi)
    nome = random.choice(nomi)
    citta, regione = random.choice(citta_regioni) # destrutturazione di una coppia di valori (citta, regione) in due variabili citta, regione
    settore = random.choice(settori)
    # distribuzione realistica: molti piccoli, pochi grandi
    fatturato = round(random.gauss(30_000, 20_000) + random.expovariate(1 / 20_000), 2)
    fatturato = max(fatturato, 500.0)
    data_iscr = data_inizio + timedelta(days=random.randint(0, 3000))
    attivo = random.random() > 0.2  # ~80% attivi
    db.append(
        {
            "id": i,
            "nome": f"{cognome} {nome}",
            "città": citta,
            "regione": regione,
            "settore": settore,
            "fatturato": fatturato,
            "data_iscrizione": data_iscr,
            "attivo": attivo,
        }
    )


import csv 

for c,r in citta_regioni:
    with open(f"clienti/{r}.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        list = [[cli["nome"], cli["città"], cli["fatturato"]] for cli in db if cli["regione"] == r]
        writer.writerow(["nome","città","fatturato"])
        writer.writerows(list)
        