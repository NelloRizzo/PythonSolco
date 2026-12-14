from sqlalchemy import create_engine

engine = create_engine("postgresql://postgres:postgres@localhost:5432/")

from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class Provincia(Base):
    __tablename__ = "province"
    codice: Mapped[int] = mapped_column(primary_key=True)
    denominazione: Mapped[str]
    sigla: Mapped[str]
    codice_regione: Mapped[int]


from sqlalchemy.orm import sessionmaker

local_session = sessionmaker(bind=engine)

for provincia in local_session().query(Provincia).all():
    print(provincia.denominazione)
