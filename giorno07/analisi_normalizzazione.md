# ANALISI IN LINGUAGGIO NATURALE
Ogni **comune** ha **un codice identificativo**, **un nome**, può essere **un capoluogo di provincia**, **un codice catastale**, e appartiene ad **una provincia**.
Ogni **provincia** ha **un codice identificativo**, **un nome**, **una sigla** e appartiene ad **una regione**.
Ogni **regione** ha **un codice identificativo** e **un nome** e appartiene ad **una ripartizione**.
Ogni **ripartizione** ha **un codice identificativo** e **un nome**.

# NOMI = Entità da Gestire
    - comune [has-a]:
        - codice (1:1) -> numero intero
        - denominazione (1:1) -> sequenza di caratteri (max 255)
        - capoluogo (1:1) -> vero/falso
        - catastale (1:1) -> sequenza di caratteri (sempre 4)
        - provincia (1:1) -> entità provincia descritta in altro luogo
            - chiave primaria per identificare la provincia: codice_provincia

        candidati chiave:
            - codice -> PK
            - denominazione, provincia <- scartata perché formata da due elementi
            - catastale <- scartata perché le sequenze di caratteri sono meno performanti nelle ricerche

    - provincia:
        - codice (1:1) -> numero intero -> PK
        - denominazione (1:1) -> sequenza di caratteri (max 255)
        - sigla (1:1) -> sequenza di caratteri (sempre 2)
        - regione (1:1) -> entità regione descritta in altro luogo
            - chiave di regione: codice_regione

    - regione:
        - codice (1:1) -> numero intero -> PK
        - denominazione (1:1) -> sequenza di caratteri (max 255)
        - ripartizione (1:1) -> entità ripartizione descritta in altro luogo
            - chiave di ripartizione: codice_ripartizione

    - ripartizione
        - codice (1:1) -> numero intero -> PK
        - denominazione (1:1) -> sequenza di caratteri (max 255)

# VERBI
    appartenere: 
        - indica una relazione forte tra due diverse entità

# TABELLE
## Ogni entità diventa una TABELLA DEL DATABASE

Tabelle (`fk` = **foreign key**, *chiave esterna*):
    - `comuni(codice_pk, denominazione, capoluogo, catastale, provincia_fk)`
    - `province(codice_pk, denominazione, sigla, regione_fk)`
    - `regioni(codice_pk, denominazione, ripartizione_fk)`
    - `ripartizioni(codice_pk, denominazione)`

## Problema:
> Voglio recuperare **tutte le info della città di Roma**:
> 1. Devo cercare *ROMA* dentro i comuni e prendere le info dalla tabella `comuni`
> 2. Devo recuperare il campo `provincia_fk` 
> 3. Tramite `provincia_fk` dalla tabella delle `province` recuperare i dati della provincia in cui si trova *ROMA*
> 4. Ripetere gli stessi passaggi per recuperare i dati della `regione` e della  `ripartizione`
