SELECT 
    r.denominazione AS regione, p.denominazione as provincia, 
    COUNT(c.denominazione) as totale_comuni,
    SUM(LENGTH(c.denominazione)),
    AVG(LENGTH(c.denominazione)),
    MAX(LENGTH(c.denominazione)),
    MIN(LENGTH(c.denominazione))
FROM
    comuni c JOIN province p
        ON c.codice_provincia = p.codice
        JOIN regioni r
            ON p.codice_regione = r.codice
WHERE
    r.denominazione IN ('Lazio', 'Campania')
GROUP BY
    r.denominazione, p.denominazione
ORDER BY r.denominazione, p.denominazione