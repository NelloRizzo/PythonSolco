DROP TABLE IF EXISTS regioni;

CREATE TABLE regioni(
    codice INTEGER NOT NULL PRIMARY KEY,
    denominazione VARCHAR(255) NOT NULL,
    codice_ripartizione INTEGER NOT NULL
);

INSERT INTO regioni(codice, denominazione, codice_ripartizione)
SELECT DISTINCT
    CAST(cod_reg AS INTEGER),
    regione,
    CAST(cod_rip AS INTEGER)
FROM 
    staging_comuni;