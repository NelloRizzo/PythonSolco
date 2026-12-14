# definizione di package "data"
# espone tutte le funzionalità (dati e procedure) che sono utilizzabili esternamente alla cartella

from .province import Province
from .region import Region
from .city import City

# tutto ciò che c'è qui dentro è esportabile (utilizzabile) fuori da questa cartella
__all__ = ["Province", "Region", "City"]
