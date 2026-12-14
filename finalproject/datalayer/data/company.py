from sqlalchemy.orm import mapped_column, Mapped, relationship
from sqlalchemy import String, ForeignKey
from .base import Base
from .city import City

class Company(Base):
    __tablename__ = "companies"
    id: Mapped[int] = mapped_column(autoincrement=True, primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    cf: Mapped[str] = mapped_column(String(16), nullable=True)
    iva: Mapped[str] = mapped_column(String(11), nullable=True)
    address: Mapped[str] = mapped_column(String(120), nullable=False)
    city_id: Mapped[int] = mapped_column(ForeignKey("cities.id"))
    city: Mapped["City"] = relationship()