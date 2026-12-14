from ...backend.data import Region
from ..data import Region as DbRegion
from .base_repository import BaseRepository
from sqlalchemy import select


class RegionsRepository(BaseRepository):

    def bulk_insert(self, regions: list[Region]):
        with self.session as session:
            try:
                db_regions = [self._region_to_db(r) for r in regions]
                session.add_all(db_regions)
                session.commit()
            except Exception as ex:
                print(ex)
                session.rollback()

    def list(self) -> list[Region]:
        try:
            with self.session as session:
                statement = select(DbRegion).order_by(DbRegion.name)
                regions = session.scalars(statement).all()
                return [self._region_from_db(r) for r in regions]
        except Exception as ex:
            print(ex)
            return []
