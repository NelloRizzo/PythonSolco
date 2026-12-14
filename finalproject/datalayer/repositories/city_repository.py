from ...backend.data import City
from ..data.city import City as DbCity
from ..data.province import Province as DbProvince
from .base_repository import BaseRepository
from sqlalchemy import select, func
from sqlalchemy.orm import joinedload


class CitiesRepository(BaseRepository):

    def bulk_insert(self, cities: list[City]):
        with self.session as session:
            try:
                db_cities = [self._city_to_db(c) for c in cities]
                session.add_all(db_cities)
                session.commit()
            except Exception as ex:
                print(ex)
                session.rollback()

    def list_all(self) -> list[City]:
        with self.session as session:
            try:
                """
                SELECT * FROM cities
                    INNER JOIN provinces ON cities.province_id = provinces.id
                        INNER JOIN regions ON provinces.region_id = regions.id
                """
                statement = select(DbCity).options(
                    joinedload(DbCity.province).joinedload(DbProvince.region)
                ).order_by(DbCity.name)
                cities = session.scalars(statement).all()
                return [self._city_from_db(c) for c in cities]
            except Exception as ex:
                print(ex)
                return []

    def total_cities(self, province_id: int) -> int:
        with self.session as session:
            try:
                statement = (
                    select(func.count())
                    .select_from(DbCity)
                    .where(DbCity.province_id == province_id)
                )
                count = session.scalar(statement)
                return count or 0
            except Exception as ex:
                print(ex)
                return 0

    def list_by_province(
        self, province_id: int, page_number: int = 0, items_per_page: int = 20
    ) -> list[City]:
        with self.session as session:
            try:
                statement = (
                    select(DbCity)
                    .options(joinedload(DbCity.province).joinedload(DbProvince.region))
                    .where(DbCity.province_id == province_id)
                    .offset(page_number * items_per_page)
                    .limit(items_per_page)
                )
                cities = session.scalars(statement).all()
                return [self._city_from_db(c) for c in cities]
            except Exception as ex:
                print(ex)
                return []
