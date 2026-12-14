from typing import Callable

from washer_ex import Washer, WasherStatus, WashException

class Dryier(Washer):
    
    def __init__(self, name: str, max: int = 10, status_callback: Callable[[Washer], None] | None = None):
        super().__init__(name, max, status_callback)
        
    def spinning(self):
        super().spinning()
        
    def dry(self):
        if self._status != WasherStatus.SPINNING:
            raise WashException(self, "Per asciugare occorre completare la centrifuga")
        print(f"Lavatrice <{self._name}> - Asciugatura")