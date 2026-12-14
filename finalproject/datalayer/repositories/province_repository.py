from ...backend.data import Province
from ..data.province import Province as DbProvince
from ..data.region import Region as DbRegion
from .base_repository import BaseRepository
from sqlalchemy import select
from sqlalchemy.orm import joinedload


class ProvincesRepository(BaseRepository):

    def bulk_insert(self, provinces: list[Province]):
        with self.session as session:
            try:
                db_provinces = [self._province_to_db(r) for r in provinces]
                session.add_all(db_provinces)
                session.commit()
            except Exception as ex:
                print(ex)
                session.rollback()

    def list_by_region(self, region_id: int) -> list[Province]:
        try:
            with self.session as session:
                statement = (
                    select(DbProvince)
                    .options(joinedload(DbProvince.region))
                    .where(DbProvince.region_id == region_id)
                    .order_by(DbProvince.name)
                )
                provinces = session.scalars(statement).all()
                return [self._province_from_db(p) for p in provinces]
        except Exception as ex:
            print(ex)
            return []
