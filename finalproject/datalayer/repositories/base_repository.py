from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from ..data.base import Base
from ...backend.data import Region, Province, City
from ..data.region import Region as DbRegion
from ..data.province import Province as DbProvince
from ..data.city import City as DbCity


class BaseRepository:
    @property
    def session(self):
        return Session(self._engine)

    def __init__(self) -> None:
        self._engine = create_engine(
            "postgresql://postgres:postgres@localhost:5432/aziende"
        )
        Base.metadata.create_all(self._engine)

    def _region_to_db(self, region: Region) -> DbRegion:
        return DbRegion(id=region.id, name=region.name)

    def _region_from_db(self, region: DbRegion) -> Region:
        return Region(id=region.id, region_name=region.name)

    def _province_to_db(self, province: Province) -> DbProvince:
        return DbProvince(
            id=province.id,
            name=province.name,
            region_id=province.region.id,
            acronym=province.acronym,
        )

    def _province_from_db(self, province: DbProvince) -> Province:
        return Province(
            id=province.id,
            name=province.name,
            acronym=province.acronym,
            region=self._region_from_db(province.region),
        )

    def _city_to_db(self, city: City) -> DbCity:
        return DbCity(id=city.id, name=city.name, province_id=city.province.id)

    def _city_from_db(self, city: DbCity) -> City:
        return City(
            id=city.id, name=city.name, province=self._province_from_db(city.province)
        )
