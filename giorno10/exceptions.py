import psycopg2 as pg

credential = [("postgre", "postgres"), ("postgres", "postgres")]

index = 0
error = True

while error:
    try:
        with pg.connect(
            host="localhost", user=credential[index][0], password=credential[index][1]
        ) as conn:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT c.denominazione, sigla FROM comuni c INNER JOIN province p ON p.codice = codice_provincia ORDER BY sigla, denominazione LIMIT 10"
            )
            for row in cursor.fetchall():
                print(f"{row[0]} ({row[1]})")
            error = False
    except pg.OperationalError as err:
        print("Si è verificato un problema, cambio utente")
        print(err)
        index = 1
    except Exception as err:
        print("Si è verificato un problema imprevisto")
        break
else:
    print("Fine")
