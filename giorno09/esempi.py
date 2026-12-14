import psycopg2 as pg


def comuni_provincia(provincia: str, page_size: int = 10, page_number: int = 0):
    result = []
    limit = str(page_size)
    offset = str(page_size * page_number)
    with pg.connect(
        host="localhost", database="postgres", user="postgres", password="postgres"
    ) as conn:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT c.denominazione, sigla FROM comuni c INNER JOIN province p ON c.codice_provincia = p.codice WHERE p.sigla = %s ORDER BY 1 LIMIT %s OFFSET %s;",
            (provincia, limit, offset),
        )
        for row in cursor.fetchall():
            result.append(f"{row[0]} ({row[1]})")
    return result


for s in comuni_provincia("RM", page_number=3):
    print(s)
