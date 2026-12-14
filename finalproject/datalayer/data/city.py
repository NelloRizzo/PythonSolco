from sqlalchemy.orm import mapped_column, Mapped, relationship
from sqlalchemy import String, ForeignKey
from .base import Base
from .province import Province

class City(Base):
    __tablename__ = "cities"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(80), nullable=False)
    province_id: Mapped[int] = mapped_column(ForeignKey("provinces.id"))
    province: Mapped["Province"] = relationship()
