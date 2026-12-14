from ..data import Province, Region, City
import pandas as pd


def load_cities():
    FILE_PATH = "./elenco-comuni.csv"

    df = pd.read_csv(FILE_PATH, sep=";", encoding="latin-1", dtype=str)

    regions = df[["Codice Regione", "Denominazione Regione"]].drop_duplicates()
    data_regions = [  # list comprehension
        Region(id=int(row["Codice Regione"]), region_name=row["Denominazione Regione"])
        for _, row in regions.iterrows()  # itera sulle righe DataFrame
    ]

    provinces = df.iloc[:, [2, 11, 14, 0]].drop_duplicates()
    data_provinces = [
        Province(
            id=int(row.iloc[0]),
            name=row.iloc[1],
            acronym=row.iloc[2],
            region=[r for r in data_regions if r.id == int(row.iloc[3])][0],
        )
        for _, row in provinces.iterrows()
    ]

    cities = df.iloc[:, [4, 6, 2]]
    data_cities = [
        City(
            id=int(row.iloc[0]),
            name=row.iloc[1],
            province=[p for p in data_provinces if p.id == int(row.iloc[2])][0],
        )
        for _, row in cities.iterrows()
    ]
    return data_regions, data_provinces, data_cities
