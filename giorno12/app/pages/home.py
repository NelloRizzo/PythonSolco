from ..page import Page
from ..datalayer import list_articles
from ..utils import show_date
from .article_card import article_card
from nicegui import ui


@ui.refreshable
def load_articles(count: int = 5):
    with ui.row().classes("w-full items-stretch"):
        for article in list_articles(count):
            article_card(article)


class HomePage(Page):
    def _body(self):
        super()._body()
        with ui.column():
            ui.label("Ultimi Articoli").classes("w-full text-center text-2xl")
            load_articles(3)
            ui.link("Leggi tutti gli articoli", "/articles").classes(
                "w-full text-center"
            )
