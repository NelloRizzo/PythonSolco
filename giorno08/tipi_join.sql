SELECT 
    c.nome AS "Cliente",
    f.numero AS "Fattura n.",
    f.importo AS "Importo"
FROM
    clienti AS c INNER JOIN fatture AS f
        ON c.id = f.cliente_id

SELECT 
    c.nome AS "Cliente",
    f.numero AS "Fattura n.",
    f.importo AS "Importo"
FROM
    clienti AS c LEFT OUTER JOIN fatture AS f
        ON c.id = f.cliente_id

SELECT 
    c.nome AS "Cliente",
    f.numero AS "Fattura n.",
    f.importo AS "Importo"
FROM
    clienti AS c RIGHT OUTER JOIN fatture AS f
        ON c.id = f.cliente_id

SELECT 
    c.nome AS "Cliente",
    f.numero AS "Fattura n.",
    f.importo AS "Importo"
FROM
    clienti AS c FULL OUTER JOIN fatture AS f
        ON c.id = f.cliente_id