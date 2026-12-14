# Come è fatto un codice fiscale?
Un codice fiscale italiano è formato da 16 caratteri alfanumerici. I primi 15 caratteri servono ad identificare la persona, mentre invece, l'ultima lettera è una lettera di controllo.
Il codice fiscale è diviso in 7 parti e cioè:

- tre lettere per l'individuazione del cognome
- tre lettere per l'individuazione del nome
- due numeri per l'anno di nascita
- una lettera per il mese di nascita
- due numeri per il giorno di nascita ed il sesso
- una lettera e tre numeri per l'individuazione del luogo di nascita
- una lettera finale di controllo

## Cognome
Dobbiamo ricavare 3 lettere per il cognome. 
Bisogna prendere la prima, la seconda e la terza consonante. 
Però potrebbe anche succedere che ci siano solo due consonanti oppure una sola; in tal caso dopo aver preso le consonanti si inizia a prendere anche le vocali. 
Se ancora mancano altre lettere per completare la nostra stringa di tre caratteri si aggiunge la lettera X.
I cognomi composti da più parole vanno considerati come se fossero una sola parola.

## Nome
Il procedimento che si utilizza per ricavare le tre lettere del nome, è uguale a quello del cognome con l'unica differenza che adesso dobbiamo prendere la prima, la terza e la quarta consonante. 
Nel caso non ci sono quattro consonanti, si prendono le prime tre e se ci sono meno di tre consonanti si effettua lo stesso procedimento del cognome.

## Anno di nascita
I due numeri dell'anno di nascita sono semplicemente le sue ultime due cifre.

## Mese di nascita
Per il mese di nascita non dobbiamo inserire il numero del mese, ma una lettera; questo perché i mesi sono 12 e lo spazio a disposizione è ristretto ad un carattere solo. Ecco qui la tabella delle lettere corrispondenti ai mesi :

|N|Mese|Lettera|
|--|--|--|
|1|	Gennaio|	A|
|2|	Febbraio|	B|
|3|	Marzo	|C|
|4|	Aprile	|D|
|5|	Maggio	|E|
|6|	Giugno	|H|
|7|	Luglio	|L|
|8|	Agosto	|M|
|9|	Settembre	|P|
|10|	Ottobre	|R|
|11|	Novembre	|S|
|12|	Dicembre	|T|

## Giorno di nascita e sesso
Per definire il giorno di nascita ed il sesso di una persona abbiamo a disposizione 2 cifre. 
Nel caso si tratti di un uomo basta usare queste 2 cifre per indicarne semplicemente il giorno di nascita (con lo zero davanti se il giorno è di una sola cifra), mentre se si tratta di una donna dobbiamo inserire il giorno di nascita sommato a 40.

## Luogo di nascita
Il luogo di nascita può essere uno degli 8100 comuni d'Italia oppure un paese straniero. 
Il metodo per calcolare il codice corrispondente, è simile a quello per il mese di nascita, perché ad ogni comune italiano o stato estero corrisponde un determinato codice formato da 1 carattere alfabetico e 3 caratteri numerici, questi codici vengono redatti dalla Direzione generale del Catasto. 

## Lettera di controllo
L'algoritmo consiste nel convertire i vari caratteri in numeri secondo la tabella sottostante e poi eseguire varie operazioni seguendo questi passi:

- Convertire in numeri i caratteri di posizione pari.
- Convertire in numeri i caratteri di posizione dispari.
- Addizionare tutti i valori ottenuti e dividerli per 26.
- Determinare una lettera alfabetica corrispondente al resto dell'operazione (vedi tabella).

### Caratteri dispari
1,0,5,7,9,13,15,17,19,21,1,0,5,7,9,13,15,17,19,21,2,4,18,20,11,3,6,8,12,14,16,10,22,25,14,23