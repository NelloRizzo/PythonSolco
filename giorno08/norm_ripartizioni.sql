-- DDL -> Data definition language

-- DROP TABLE nome_tabella
-- elimina la tabella che si chiama "ripartizioni"
-- se è già presente nel database
DROP TABLE IF EXISTS ripartizioni; 
-- CREATE TABLE nome_tabella(campo1, ... campoN)
-- crea una nuova tabella
CREATE TABLE ripartizioni( -- desidero create la tabella "ripartizioni"
    -- campo "codice" di tipo intero 
    -- vincoli: NOT NULL -> significa che in fase di inserimento deve essere necessariamente presente un valore per questo campo
    --          PRIMARY KEY -> significa che questo campo è chiave primaria
    codice INTEGER NOT NULL PRIMARY KEY,
    -- campo "denominazione" -> è una sequenza variabile di caratteri lunga al massimo 255 caratteri
    denominazione VARCHAR(255) NOT NULL
);

-- DML -> Data manipulationa language
INSERT INTO -- seguito dal nome della tabella
    ripartizioni( -- e dall'elenco dei campi che voglio valorizzare
        codice, denominazione)
-- i dati da inserire li prendo direttamente da una SELECT
SELECT DISTINCT 
    CAST(cod_rip AS INTEGER), ripartizione 
FROM 
    staging_comuni;

SELECT * FROM ripartizioni;