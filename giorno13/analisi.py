"""
Cos'è una <lavatrice>?

Una <lavatrice> ha <"un" suo nome> che la distingue tra le altre lavatrici
ha <"una" portata massima> e [può essere caricata] con un carico non
superiore alla portata, dopo il caricamento può [lavare],
dopo il lavaggio può [centrifugare].

1 Lavatrice "has a": [Noun, Concetti]
  - 1 nome -> è una sequenza di caratteri
  - 1 portata -> è un numero intero

  [Verbs, Azioni]
  carica(kg)
  lava
  centrifuga
"""


class Lavatrice:
    _nome: str
    _portata: int

    @property
    def nome(self):
        return self._nome

    @property
    def portata(self):
        return self._portata

    @nome.setter
    def nome(self, valore):
        if valore != "":
            self._nome = valore
        else:
            print("Impossibile impostare un valore vuoto")

    def __init__(self, nome: str, portata: int):
        """
        Costruttore: ha il compito di inizializzare correttamente gli attributi della classe quando
        si vuole usare un oggetto classificato secondo le specifiche in essa riportate (ISTANZE della classe)
        """
        self._nome = nome
        self._portata = portata
        self._puo_lavare = False
        self._puo_centrifugare = False

    def carica(self, kg: int):
        """
        Metodo: una funzione che implementa un'azione che le ISTANZE sono in grado di svolgere
        """

        if kg > self._portata:
            print(
                f"La lavatrice <{self._nome}> non supporta {kg} di bucato (max {self._portata} kg)"
            )
        else:
            print(
                f"La lavatrice <{self._nome}> con portata massima di {self._portata} kg viene caricata"
            )
            self._puo_lavare = True

    def lava(self):
        if self._puo_lavare:
            self._puo_lavare = False
            print(f"La lavatrice <{self.nome} sta lavando")
            self._puo_centrifugare = True
        else:
            print(f"La lavatrice <{self.nome} non può ancora lavare")

    def centrifuga(self):
        if self._puo_centrifugare:
            print(f"La lavatrice <{self.nome}> sta centrifugando")
            self._puo_centrifugare = False
        else:
            print(f"La lavatrice <{self.nome} non può ancora centrifugare")


lav1 = Lavatrice("Lavatrice 1", 10)
# lav1._nome = "Lavatrice 1"
# lav1._portata = 10

lav2 = Lavatrice("Lavatrice 2", 15)
# lav2._nome = "Lavatrice 2"
# lav2._portata = 15

print(f"{lav1._nome} ha una portata di {lav1._portata} kg")
print(f"{lav2._nome} ha una portata di {lav2._portata} kg")

lav1.carica(9)
lav2.carica(16)

lav3 = Lavatrice("Lavatrice 3", 5)
# lav3._portata = 100
lav3.nome = ""
lav3.carica(10)
print(f"Portata della lavatrice {lav3.nome}: {lav3.portata} kg")
lav3.carica(5)
#lav3.lava()
lav3.centrifuga()
lav3.lava()
lav3.centrifuga()
