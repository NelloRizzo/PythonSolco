DROP TABLE IF EXISTS comuni;

CREATE TABLE comuni(
    codice INTEGER NOT NULL PRIMARY KEY,
    denominazione VARCHAR(255) NOT NULL,
    capoluogo BIT NOT NULL,
    catastale CHAR(4) NOT NULL,
    codice_provincia INTEGER NOT NULL
);

INSERT INTO comuni(codice, denominazione, capoluogo, catastale, codice_provincia)
SELECT
    CAST(cod_com_alfa AS INTEGER),
    denominazione,
    CAST(capoluogo AS BIT),
    catastale,
    CAST(cod_provincia AS INTEGER)
FROM 
    staging_comuni