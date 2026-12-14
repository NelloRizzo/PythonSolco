class Washer:
    
    def __init__(self, name: str, max: int = 10):
        self._name = name
        self._max = max
        self._status = "idle"
        
    def load(self, kg: int):
        if self._status == "idle":
            if kg > self._max:
                self._status = "overload"
                print(f"Lavatrice {self._name} - Carico troppo elevato (max {self._max} kg)")
            else:
                self._status = "loaded"
                self._kg = kg
                print(f"Lavatrice {self._name} - Caricati {kg} kg di bucato")
        else:
            self._status = "bad state"
    
    def wash(self):
        if self._status == "loaded":
            self._status = "washing"
            print(f"Lavatrice {self._name} - Lavaggio in corso di {self._kg} kg di bucato")
        else:
            self._status = "unloaded"
            print(f"Lavatrice {self._name} - Prima devi caricare il bucato")
            
    def spinning(self):
        if self._status == "washing":
            self._status = "spinning"
            print(f"Lavatrice {self._name} - Centrifuga in corso")
        else:
            self._status = "unwashed"
            print(f"Lavatrice {self._name} - Prima occorre avviare il lavaggio")
    
    def stop(self):
        if self._status == "spinning":
            self._status = "idle"
            print(f"Lavatrice {self._name} - Lavaggio terminato e sportello aperto")
        else:
            self._status = "unspun"
            print(f"Lavatrice {self._name} - Ciclo di lavaggio/centrifuga non completato")
