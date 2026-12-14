import psycopg2 as pg

conn = pg.connect(
    host="localhost",
    database="postgres",
    user="postgres",
    password="postgres",
    port=5432,
)
cursor = conn.cursor()

query_insert = "INSERT INTO rubrica(nome, telefono) VALUES (%s, %s)"
query_select = "SELECT id, nome, telefono FROM rubrica WHERE id = %s"
query_update = "UPDATE rubrica SET nome = %s, telefono = %s WHERE id = %s"
query_delete = "DELETE FROM rubrica WHERE id = %s"
query_select_all = (
    "SELECT id, nome, telefono FROM rubrica ORDER BY nome LIMIT %s OFFSET %s"
)


# Operazioni CRUD
# CREATE
def create(nome: str, telefono: str):
    cursor.execute(query_insert, (nome, telefono))


# READ
def read(id: int):
    cursor.execute(query_select, (str(id)))
    record = cursor.fetchone()
    return record


# UPDATE
def update(id: int, nuovo_nome: str, nuovo_tel: str):
    cursor.execute(query_update, (nuovo_nome, nuovo_tel, str(id)))


# DELETE
def delete(id: int):
    cursor.execute(query_delete, (str(id)))


# esempi:
create("Archimede", "31415926")
contatto = read(5)
print(contatto)
update(5, "Pitagorico", "3.1415926")
contatto = read(5)
print(contatto)
delete(2)

item_per_pagina = 5
numero_pagina = 1
cursor.execute(query_select_all, (item_per_pagina, item_per_pagina * numero_pagina))
all_records = cursor.fetchall()
print(f"Id\tNome\tTelefono")
for riga in all_records:
    print(f"{riga[0]}\t{riga[1].upper()}\t{riga[2]}\t{len(riga[2])}")

conn.commit()
conn.close()
