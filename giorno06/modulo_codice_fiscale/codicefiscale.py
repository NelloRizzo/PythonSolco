"""
Implementazione dell'algoritmo per il calcolo del codice fiscale.
"""

from datetime import date
from fpdf import FPDF


def salva_cf(
    pdf_file_name: str,
    cognome: str,
    nome: str,
    data_nascita: date,
    citta_nascita: str,
    sesso: str,
) -> None:
    cf = calcolo_cf(cognome, nome, data_nascita, citta_nascita, sesso)
    # definire il formato tessera del documento
    doc = FPDF(orientation="P", unit="mm", format=(85.6, 54))
    # aggiunge una pagina
    doc.add_page()
    doc.set_auto_page_break(False)

    # disegna un bordo
    doc.set_draw_color(100, 100, 100)
    doc.set_line_width(0.5)
    doc.rect(x=2, y=2, w=81.6, h=50, round_corners=True)

    # scrive il codice fiscale
    doc.set_font("Helvetica", size=16)

    doc.set_xy(12, 36)
    doc.set_text_color(255,0,0)
    doc.cell(w=71, text=cf, align="C")
    # scrivere il codice fiscale
    doc.output(pdf_file_name)


def calcolo_cf(
    cognome: str, nome: str, data_nascita: date, citta_nascita: str, sesso: str
) -> str:
    # dobbiamo gestire il cognome
    gc = gestione_cognome(cognome)
    # dobbiamo gestire il nome
    gn = gestione_nome(nome)
    # dobbiamo gestire data di nascita e sesso
    gd = gestione_data(data_nascita, sesso)
    # dobbiamo gestire il comune di nascita
    gcn = gestione_comune(citta_nascita)
    # dobbiamo calcolare il codice di controllo (l'ultimo carattere)
    cf = f"{gc}{gn}{gd}{gcn}"  # primi 15 caratteri del codice fiscale
    cc = _calcola_controllo(cf)
    return f"{cf}{cc}"


def _calcola_controllo(cf: str) -> str:
    """
    L'algoritmo consiste nel convertire i vari caratteri in numeri secondo la tabella sottostante
    e poi eseguire varie operazioni seguendo questi passi:
    - Convertire in numeri i caratteri di posizione pari.
    - Convertire in numeri i caratteri di posizione dispari.
    Addizionare tutti i valori ottenuti e dividerli per 26.
    Determinare una lettera alfabetica corrispondente al resto dell'operazione (vedi tabella).
    """
    somma = 0
    dispari = [
        1,
        0,
        5,
        7,
        9,
        13,
        15,
        17,
        19,
        21,
        2,
        4,
        18,
        20,
        11,
        3,
        6,
        8,
        12,
        14,
        16,
        10,
        22,
        25,
        24,
        23,
    ]
    for i in range(0, 15):
        carattere = cf[i]
        posizione = ord(carattere) - (
            ord("A") if carattere >= "A" and carattere <= "Z" else ord("0")
        )
        somma += dispari[posizione] if i % 2 == 0 else posizione

    return chr(ord("A") + somma % 26)


import csv


def gestione_comune(comune: str):
    comune = (
        comune.upper()
    )  # per confronto tra stringhe è preferibile mettere in maiuscolo (o minuscolo - lower())
    comuni = []  # l'elenco dei comuni
    with open("./elenco-comuni.csv", "r", encoding="latin-1") as f:  # apro il file
        # un reader di csv legge i campi in un elenco di righe (delimitatore di campo = ";")
        contenuto = csv.reader(f, delimiter=";")
        for riga in contenuto:  # attraverso tutto il contenuto
            # prendo i campi che mi servono e creo un dizionario per ogni comune
            comuni.append({"nome": riga[6].upper(), "catastale": riga[19]})
        # escludo la prima riga di intestazione perché non mi serve
        comuni = comuni[1:]
    print(f"DEBUG: Primi 10 comuni: {comuni[:10]}")

    for c in comuni:  # attraverso i comuni letti
        if c["nome"] == comune:  # se trovo il comune che mi interessa
            codice = c["catastale"]  # prendo il codice
            break  # e termino l'if
    else:  # se il for termina
        codice = "X000"  # non ho trovato il comune e restituisco una stringa di comodo

    return codice  # restituisco il codice


def gestione_data(data_nascita: date, sesso: str) -> str:
    # I due numeri dell'anno di nascita sono semplicemente le sue ultime due cifre.
    # data_nascita.year preleva la data
    # str() -> trasforma l'anno in stringa
    # [-2:] -> prende gli ultimi due caratteri
    anno = str(data_nascita.year)[-2:]
    # Per il mese di nascita non dobbiamo inserire il numero del mese, ma una lettera;
    # questo perché i mesi sono 12 e lo spazio a disposizione è ristretto ad un carattere solo.
    # Ecco qui la tabella delle lettere corrispondenti ai mesi :
    # ['A','B','C','D','E','H','L','M','P','R','S','T']
    caratteri_mesi = ["A", "B", "C", "D", "E", "H", "L", "M", "P", "R", "S", "T"]
    mese = data_nascita.month  # prendo il numero mese dalla data di nascita
    lettera_mese = caratteri_mesi[
        mese - 1
    ]  # prendo il carattere dalla lista corrispondente al mese
    # Per definire il giorno di nascita ed il sesso di una persona abbiamo
    # a disposizione 2 cifre.
    # Nel caso si tratti di un uomo basta usare queste 2 cifre per
    # indicarne semplicemente il giorno di nascita (con lo zero davanti se il giorno
    # è di una sola cifra), mentre se si tratta di una donna dobbiamo inserire
    # il giorno di nascita sommato a 40.

    # prendo il giorno di nascita e aggiungo 0 se sesso == m altrimenti aggiungo 40
    giorno = data_nascita.day + (0 if sesso == "m" else 40)
    # restituisce anno + lettera associata al mese + giorno a due cifre (con 0 se giorno < 10)
    return f"{anno}{lettera_mese}{giorno:02d}"


def gestione_nome(nome: str) -> str:
    """
    Il procedimento che si utilizza per ricavare le tre lettere del nome,
    è uguale a quello del cognome con l'unica differenza che adesso dobbiamo
    prendere la prima, la terza e la quarta consonante.
    Nel caso non ci sono quattro consonanti, si prendono le prime tre
    e se ci sono meno di tre consonanti si effettua
    lo stesso procedimento del cognome.
    """
    c, v = separa_lettere(nome)
    if len(c) > 3:  # se ci sono più di 3 consonanti
        c = c[0] + c[2:]  # allora dentro c metto la prima e le altre dalla terza in poi
    # creo c + v + X e prendo i primi 3 caratteri
    return f"{c}{v}XXX"[:3]


def gestione_cognome(cognome: str) -> str:
    """
    Dobbiamo ricavare 3 lettere per il cognome.
    Bisogna prendere la prima, la seconda e la terza consonante.
    Però potrebbe anche succedere che ci siano solo due consonanti
    oppure una sola; in tal caso dopo aver preso le consonanti si
    inizia a prendere anche le vocali.
    Se ancora mancano altre lettere per completare la nostra
    stringa di tre caratteri si aggiunge la lettera X.
    I cognomi composti da più parole vanno considerati
    come se fossero una sola parola.
    Es.
        ROSSI -> RSS
        LI -> LIX
        ARI -> RAI
    """
    c, v = separa_lettere(cognome)  # prendo le consonanti in c e le vocali in v
    # creo c + v + X e prendo i primi 3 caratteri
    return f"{c}{v}XXX"[:3]


def separa_lettere(testo: str) -> tuple[str, str]:
    """
    Separa le consonanti dalle vocali e le restituisce per l'utilizzo
    """
    # prende tutte le lettere alfabetiche
    # prima mette il testo in maiuscolo [testo.upper()]
    lettere = [c for c in testo.upper() if c >= "A" and c <= "Z"]
    print(f"DEBUG: Lettere di {testo}: {lettere}")
    # le consonanti sono le lettere diverse da AEIOU
    cons = [c for c in lettere if c not in "AEIOU"]
    print(f"DEBUG: Consonanti in {lettere}: {cons}")
    # le vocali sono le lettere che non sono state inserite dentro "cons"
    voc = [c for c in lettere if c not in cons]
    print(f"DEBUG: Vocali in {lettere}: {voc}")
    # restituiamo una tupla (in questo caso una coppia di valori)
    # separattore.join(lista) prende i caratteri presenti nella lista
    # e li unisce in una stringa separandoli con il separatore
    # Esempio:
    # lista = ["A","B","C"]
    # "-".join(lista) restituisce "A-B-C"
    return "".join(cons), "".join(voc)
