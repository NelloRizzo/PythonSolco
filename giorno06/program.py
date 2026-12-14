cognome = "rizzo"
nome = "aniello"
data_nascita = "6/6/1968"
citta_nascita = "vallo della lucania"
sesso = "m"

from modulo_codice_fiscale import calcolo_cf, salva_cf
from datetime import datetime

dn = datetime.strptime(data_nascita, "%d/%m/%Y")
print(dn)

cf = calcolo_cf(cognome=cognome, nome=nome, data_nascita=dn,
                citta_nascita=citta_nascita, sesso=sesso)
print(f"Il codice fiscale associato all'anagrafica è: {cf}")

#from modulo_codice_fiscale import separa_lettere, _calcola_controllo
#print(separa_lettere("prova di funzionamento"))

salva_cf("./cf.pdf", cognome=cognome, nome=nome, data_nascita=dn,
                citta_nascita=citta_nascita, sesso=sesso)
