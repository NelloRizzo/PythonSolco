import sqlite3
import psycopg2

# mi collego ad un database che si trova nella stessa cartella e che si chiama "azienda.db"
# conn = sqlite3.connect("azienda.db")
conn = psycopg2.connect(host="localhost", database="postgres", user="postgres", password="postgres", port=5432)
# il cursore serve per inviare i comandi e ottenere le risposte
cursor = conn.cursor()
# eseguo il comando che cancella la tabella rubrica se esiste già sul database
cursor.execute("DROP TABLE IF EXISTS rubrica;")
# creo la tabella rubrica sul database
cursor.execute(
    # "CREATE TABLE rubrica(id INTEGER PRIMARY KEY AUTOINCREMENT, nome VARCHAR(20), telefono VARCHAR(20));"
    "CREATE TABLE rubrica(id SERIAL PRIMARY KEY, nome VARCHAR(20), telefono VARCHAR(20));"
)
# inserisco due record nella tabella
cursor.execute(
    "INSERT INTO rubrica(nome, telefono) VALUES ('Paperino', '123456'), ('Topolino', '654321');"
)
# recupero tutte le righe della tabella
cursor.execute("SELECT id, nome, telefono FROM rubrica ORDER BY nome DESC;")
# prendo la prima riga (fetchone)
with open("rubrica.html", "w") as f:
    f.write(f"<!DOCTYPE html><html><head><title>Rubrica</title><body><h1>La mia rubrica</h1><table><tr><th>Nome</th><th>Telefono</th></tr>")
    for row in cursor.fetchall():
    # e la stampo a video
        print(f"Nome: {row[1]}\tTelefono: {row[2]}")
        f.write(f"<tr><td>{row[1]}</td><td>{row[2]}")    
    f.write("</table></body></html>")
# commissiona le modifiche rendendole permanenti
conn.commit()
# IMPORTANTISSIMO: chiudere la connessione quando non serve
conn.close()
