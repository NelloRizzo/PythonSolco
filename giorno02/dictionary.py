dic1 = { 1: "uno", 2: "due", 3: "tre" } # dizionario con chiavi intere e valori stringa
print(dic1)
dic2 = { "a": 1, "b": 2, "c": 3 } # dizionario con chiavi stringa e valori interi
print(dic2)
dic3 = { "nome": "Nello", "cognome": "Rossi", "eta": 30 } # dizionario con chiavi stringa e valori di tipo diverso
print(dic3)

et_dic = { "nome": "Nello", 2: "Rossi", 1.3: 30} # dizionario con chiavi eterogenee e valori di tipo diverso
print(et_dic)
print(et_dic[1.3]) # stampa il valore associato alla chiave 3.14