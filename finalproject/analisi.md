# Progetto Finale corso Python

## Obiettivi

Realizzare un'applicazione che consenta di gestire in un sistema complesso 
```
PostgreSQL -> Python -> Web Client
```

Il punto di partenza è il file ```Pianificazione_finta.xlsx``` da quale estrarre le aziende da caricare sul database.

Alla fine l'applicazione deve consentire:
1. Inserimento bulk da file (v. sopra)
2. Inserimento singola azienda
3. Modifica dati azienda
4. Eliminazione di azienda (soft?)
5. Elenco delle aziende censite

## Analisi dei dati

Dal file in input ricaviamo una prima versione del dato da gestire.

**Azienda**
|Campo|Tipo di dato|Annotazioni|Scelta|
|-|-|-|-|
| Partner||Considerazioni|Manteniamo come testo|
| Ragione e denominazione sociale|Testo||
| Classificazione dimensionale||Ragionare|Categoria a sé stante|
| Codice fiscale|Testo 11/16 caratteri|Validare?|
| Partita IVA|Testo 11 caratteri|Validare?|
| Matricola INPS|Test||
| Regione||Ragionare|Meglio avere un elenco di regioni e province
| Provincia||Ragionamento|Vedi sopra|
| Numero di lavoratori in organico (opzionale)|Numerico||
| Numero di dipendenti stagionali|Numerico||
| Numero dipendenti aziendali in formazione|Numerico||
| Settore di attività (Anomalie derivanti da case diverso)||Ragionare|Classificazione a sé stante|
| Codice ATECO (anomalie numeriche anziché testo)|Testo|Attenzione alle anomalie|
| CCNL||Ragioniamoci|Classificazione a sé stante|
| RSU/RSA|Logico||
| Regime||Ragionamoci|Classificazione a sé stante|
| Indirizzo|Testo|Ragioniamo sull'opportunità di estrapolare la città| 
| Telefono|Testo||
| Email|Testo| Validazione?|
| Rappresentante Legale| Testo||
| Referente Aziendale| Testo ||

## Entità da gestire

1. Azienda
2. Classificazione dimensionale
    - Classificazione Azienda
        - Nome
3. Regioni province e comuni
    1. Regioni
        - Regione:
            - Nome
    2. Province
        - Provincia:
            - Regione
            - Nome - lunghezza variabile
            - Sigla - lunghezza fissa a 2 caratteri
        - key candidates: (Nome), (Sigla)
            - Primary key: Sigla
    3. Comuni
        - Comune:
            - Nome
            - Provincia 
        - key candidates: (Nome, Provincia)
            - Primary key: surrogate key -> intero aggiunto ad hoc 
                - id intero autoincremento
4. Settore di attività
    - Settore
        - Nome
5. Tipo di CCNL
    - Contratto
        - Nome
6. Regime
    - Regime
        - Nome