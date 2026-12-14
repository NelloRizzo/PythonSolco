SELECT 
    *
FROM 
    regioni
WHERE
    denominazione = 'Campania'

SELECT 
    *
FROM 
    ripartizioni
WHERE 
    codice = 4


SELECT 
    *
FROM 
    regioni, ripartizioni
WHERE -- JOIN (ANSI JOIN)
    codice_ripartizione = ripartizioni.codice