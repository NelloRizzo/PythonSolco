DROP MATERIALIZED VIEW IF EXISTS comuni_denormalizzati;

CREATE MATERIALIZED VIEW 
    comuni_denormalizzati AS
SELECT
    c.codice AS codice,
    c.denominazione AS comune,
    p.sigla as provincia,
    r.denominazione as regione,
    ri.denominazione as ripartizione,
    c.catastale
FROM
    comuni c INNER JOIN province p ON c.codice_provincia = p.codice
        INNER JOIN regioni r ON r.codice = p.codice_regione
        INNER JOIN ripartizioni ri ON r.codice_ripartizione = ri.codice
WITH DATA

REFRESH MATERIALIZED VIEW comuni_denormalizzati;