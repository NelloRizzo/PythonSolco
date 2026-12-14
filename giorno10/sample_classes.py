from datetime import date, datetime


class Persona:

    def __init__(self, nome: str, cognome: str, data: date):
        self.nome = nome
        self.cognome = cognome
        self.data_nascita = data

    def descriviti(self):
        print(
            f"Ciao, mi chiamo {self.cognome} {self.nome} e sono nato nel {self.data_nascita.year}"
        )

    def eta(self):
        return datetime.now().year - self.data_nascita.year


paperino = Persona("Paperino", "Paolino", date(2026, 11, 20))
paperino.nome = "PAPERINO"
# paperino.cognome = "Paolino"

paperone = Persona("Paperon", "De' Paperoni", date(1970, 1, 1))
paperone.nome = "Paperone"
# paperone.cognome = "De' Paperoni"

print(paperone.nome)
print(paperino.nome)

paperino.descriviti()
paperone.descriviti()

print(f"{paperino.nome} ha {paperino.eta()} anni")
print(f"{paperone.nome} ha {paperone.eta()} anni")
