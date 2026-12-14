from sqlalchemy.orm import mapped_column, Mapped
from sqlalchemy import String
from .base import Base


class Region(Base):
    __tablename__ = "regions"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(80), nullable=False, unique=True)
