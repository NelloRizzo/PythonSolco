from .backend import load_cities
from .datalayer import RegionsRepository, ProvincesRepository, CitiesRepository

all_regions, all_provinces, all_cities = load_cities()

print([(c.name, c.province.name) for c in all_cities if c.name == "Calliano"])

repo = RegionsRepository()
repo.bulk_insert(all_regions)

repo = ProvincesRepository()
repo.bulk_insert(all_provinces)

repo = CitiesRepository()
repo.bulk_insert(all_cities)
