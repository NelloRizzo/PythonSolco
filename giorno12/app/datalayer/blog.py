from sqlalchemy import create_engine, String, select, ForeignKey, DateTime, func
from sqlalchemy.orm import (
    DeclarativeBase,
    Mapped,
    mapped_column,
    Session,
    relationship,
    selectinload,
)
from datetime import datetime

engine = create_engine("postgresql://postgres:postgres@localhost:5432/blog")


class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    username: Mapped[str] = mapped_column(String(80), unique=True, nullable=False)
    password: Mapped[str] = mapped_column(String(255), nullable=False)


class Article(Base):
    __tablename__ = "articles"
    id: Mapped[int] = mapped_column(primary_key=True, name="id", autoincrement=True)
    title: Mapped[str] = mapped_column(String(80), name="titolo", nullable=False)
    content: Mapped[str] = mapped_column(String(1024), nullable=False)
    author_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    date: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    author: Mapped["User"] = relationship()


def get_user(username: str) -> User:
    with Session(engine) as session:
        try:
            select_user = select(User).where(User.username == username)
            user = session.execute(select_user).scalar_one()
        except:
            raise ValueError("Errore nel caricamento dell'utente")
        return user


def publish(title: str, content: str, author: User):
    with Session(engine) as session:
        try:
            article = Article(
                title=title, content=content, author=author, date=datetime.now()
            )
            print("Pubblicazione di: ", title, content, author.username)
            session.add(article)
            session.commit()
            print("Articolo pubblicato")
        except Exception as e:
            session.rollback()
            print("Errore nell'inserimento dell'articolo", e)
            raise

def count_articles():
    with Session(engine) as session:
        statement = select(func.count()).select_from(Article)
        return session.execute(statement).scalar()
        
def list_articles(page_size: int | None = None, page_number: int = 0):
    result = []

    with Session(engine) as session:
        statement = (
            select(Article)
            .order_by(Article.date.desc())
            .options(selectinload(Article.author))
        )
        if page_size is not None:
            statement = statement.limit(page_size).offset(page_size * page_number)
        articles = session.scalars(statement).all()
        for article in articles:
            result.append(article)
    return result


def get_article(id: int) -> Article:
    with Session(engine) as session:
        article = (
            select(Article)
            .where(Article.id == id)
            .options(selectinload(Article.author))
        )
        return session.execute(article).scalar_one()


Base.metadata.create_all(engine)  # crea tutte le tabelle


def seed():
    with Session(engine) as session:
        nello = User(username="nellorizzo@live.it", password="")
        session.add(nello)
        session.commit()
        session.refresh(nello)  # per avere l'id
    publish("Primo", "Questo è il primo articolo", nello)
    publish("Secondo", "Questo è il secondo articolo", nello)


def sample():
    list = list_articles()
    for item in list:
        print(f"{item.title} di {item.author.username}")
