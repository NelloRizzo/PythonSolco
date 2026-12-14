SELECT
    re.codice AS id_regione,
    re.denominazione AS regione,
    ri.denominazione AS ripartizione
FROM 
    regioni AS re, ripartizioni AS ri
WHERE
    re.codice_ripartizione = 
    ri.codice
