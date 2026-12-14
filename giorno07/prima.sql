
SELECT -- 3. passa i record alla select uno a uno
    -- qui sono raccontati i campi da visualizzare per ogni record
    denominazione,
    provincia,
    sigla,
    regione,
    ripartizione
FROM -- 1. legge tutti i record della sorgente
    staging_comuni 
WHERE -- 2. filtra i dati secondo criteri logici
    -- sigla = 'RM'
    -- operatori di confronto:
    -- > < >= <= = uguale <> diverso
    -- operatori logici: AND OR NOT
    ripartizione = 'Nord-ovest'
    AND
    capoluogo = '1'
ORDER BY -- subito dopo la select
    regione ASC, provincia ASC
