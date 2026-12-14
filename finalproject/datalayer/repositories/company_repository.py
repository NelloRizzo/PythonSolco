from .base_repository import BaseRepository
from ..data.company import Company as DbCompany
from ...backend.data.company import Company
from ...backend.data.city import City


class CompaniesRepository(BaseRepository):
    def save(self, company: Company):
        with self.session as session:
            try:
                data = DbCompany(
                    name=company.name,
                    cf=company.cf,
                    iva=company.iva,
                    address=company.address,
                    city_id=company.city_id,
                )
                session.add(data)
                session.commit()
            except Exception as ex:
                print(ex)
                session.rollback()
