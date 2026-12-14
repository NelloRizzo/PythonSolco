DROP TABLE IF EXISTS clienti;

DROP TABLE IF EXISTS fatture;

CREATE TABLE clienti (
    id SERIAL NOT NULL PRIMARY KEY,
    nome VARCHAR(255) NOT NULL
)

CREATE TABLE fatture (
    id SERIAL NOT NULL PRIMARY KEY,
    numero INTEGER NOT NULL,
    importo NUMERIC(10, 2) NOT NULL,
    cliente_id INTEGER NOT NULL
)

INSERT INTO
    clienti (nome)
VALUES ('Paperino'),
    ('Topolino'),
    ('Archimede');

INSERT INTO
    fatture (numero, importo, cliente_id)
VALUES (1, 100, 1),
    (2, 200, 2),
    (3, 300, 1),
    (4, 400, 10)