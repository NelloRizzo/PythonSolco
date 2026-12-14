DROP TABLE IF EXISTS "province";

CREATE TABLE province(
    codice INTEGER NOT NULL PRIMARY KEY,
    denominazione VARCHAR(255) NOT NULL,
    sigla CHAR(2) NOT NULL,
    codice_regione INTEGER NOT NULL
);

INSERT INTO province(codice, denominazione, sigla, codice_regione)
SELECT DISTINCT
    CAST(cod_provincia AS INTEGER),
    provincia,
    sigla,
    CAST(cod_reg AS INTEGER)
FROM staging_comuni