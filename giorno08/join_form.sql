SELECT
    re.codice AS id_regione,
    re.denominazione AS regione,
    ri.denominazione AS ripartizione
FROM 
    regioni AS re JOIN ripartizioni AS ri
        ON re.codice_ripartizione = ri.codice
WHERE 
    ri.denominazione = 'Sud'