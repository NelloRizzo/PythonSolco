class ContoCorrente:

    def __init__(self, numero: str, proprietario: str = "", cf: str = ""):
        self.__numero = numero
        self.__saldo = 0.0
        self.__proprietario = proprietario
        self.__cf = cf

    @property  # getter
    def saldo(self):
        return self.__saldo

    @property
    def proprietario(self):
        return self.__proprietario

    @proprietario.setter
    def proprietario(self, nome: str):
        self.__proprietario = nome
        
    @property
    def codice_fiscale(self):
        return self.__cf
    
    @codice_fiscale.setter
    def codice_fiscale(self, valore: str):
        if (len(valore ) != 16):
            print("Codice fiscale errato. Nessuna modifica effettuata")
            raise RuntimeError("Codice fiscale errato")
        else:
            print("Codice fiscale cambiato")
            self.__cf = valore

    def dammi_saldo(self):
        print(
            f"Il conto corrente n. {self.__numero} di {self.__proprietario} ha saldo {self.__saldo} €"
        )

    def versamento(self, quanto: float):
        self.__saldo += quanto

    def prelievo(self, quanto: float):
        if self.__saldo >= quanto:
            self.__saldo -= quanto
        else:
            print(
                f"Impossibile effettuare il prelievo dal conto {self.__numero}: fondi insufficienti"
            )
