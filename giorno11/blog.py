from sqlalchemy import create_engine, String, select, ForeignKey
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session, relationship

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
            article = Article(title=title, content=content, author=author)
            print("Pubblicazione di: ", title, content, author.username)
            session.add(article)
            session.commit()
            print("Articolo pubblicato")
        except :
            session.rollback()
            print("Errore nell'inserimento dell'articolo")


def list_articles():
    result = []

    from sqlalchemy.orm import selectinload

    with Session(engine) as session:
        statement = select(Article).options(selectinload(Article.author))
        articles = session.scalars(statement).all()
        for article in articles:
            result.append(article)
    return result


Base.metadata.create_all(engine)  # crea tutte le tabelle

nello = User(username="nellorizzo@live.it", password="")
publish("Primo", "Questo è il primo articolo", nello)
publish("Secondo", "Questo è il secondo articolo", nello)

list = list_articles()
for item in list:
    print(f"{item.title} di {item.author.username}")
