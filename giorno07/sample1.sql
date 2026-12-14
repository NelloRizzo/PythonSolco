SELECT 
    cod_com_alfa AS codice,
    denominazione AS "nome comune",
    provincia AS prov,
    regione reg,
    ripartizione
FROM
    staging_comuni
WHERE
    denominazione LIKE '_il%'
ORDER BY
    ripartizione, regione, provincia
LIMIT 20 OFFSET 20 * 0

    