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
print(f"id_cliente\tnome\tcitta\tregione\tsettore\tfatturato_annuo\tdata_iscrizione\tattivo")
for cliente in db:
    print(f"{cliente["id"]}\t{cliente["nome"]}\t{cliente["città"]}\t{cliente["regione"]}\t{cliente["settore"]}\t{cliente["fatturato"]}\t{cliente["data_iscrizione"].isoformat()}\t{cliente["attivo"]}")

clienti_lazio = [cliente for cliente in db if cliente["regione"] == "Lazio"]

print("Clienti del Lazio:")
for cliente in clienti_lazio:
    print(f"{cliente["id"]}\t{cliente["nome"]}\t{cliente["città"]}\t{cliente["regione"]}\t{cliente["settore"]}\t{cliente["fatturato"]}\t{cliente["data_iscrizione"].isoformat()}\t{cliente["attivo"]}")

fatt_gt_15m = [cliente for cliente in clienti_lazio if cliente["fatturato"] > 15_000]

print("Clienti del Lazio con fatturato > 15m:")
for cliente in fatt_gt_15m:
    print(f"{cliente["id"]}\t{cliente["nome"]}\t{cliente["città"]}\t{cliente["regione"]}\t{cliente["settore"]}\t{cliente["fatturato"]}\t{cliente["data_iscrizione"].isoformat()}\t{cliente["attivo"]}")

with open("clienti.csv", "w", encoding="utf-8") as f:
    f.write("id,nome,città,regione,settore,fatturato,data_iscrizione,attivo\n")
    for cliente in db:
        f.write(f"{cliente["id"]},{cliente["nome"]},{cliente["città"]},{cliente["regione"]},{cliente["settore"]},{cliente["fatturato"]},{cliente["data_iscrizione"].isoformat()},{cliente["attivo"]}\n")
        
import csv
with open("clienti.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(row["nome"], row["fatturato"])
        
with open("clienti_lazio.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["nome","fatturato"])
    writer.writerows([[cliente["nome"], cliente["fatturato"]] for cliente in db if cliente["regione"] == "Lazio"])