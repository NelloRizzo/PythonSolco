from ..page import Page
from ..datalayer import list_articles, count_articles
from ..utils import show_date
from .paginator import show_paginator
from .article_card import article_card

from nicegui import ui


class ArticlesPage(Page):
    _page_size: int = 3
    _page_number: int = 0
    _total_articles: int = 0

    @ui.refreshable_method
    def load_articles(self):
        def prev():
            self._page_number -= 1
            self.load_articles.refresh()

        def next():
            self._page_number += 1
            self.load_articles.refresh()

        show_paginator(
            self._total_articles, self._page_size, self._page_number, prev, next
        )

        with ui.row().classes("w-full items-stretch"):
            for article in list_articles(
                page_size=self._page_size, page_number=self._page_number
            ):
                article_card(article)

    def _body(self):

        def write():
            ui.navigate.to("/write")

        super()._body()

        self._total_articles = count_articles() or 0

        with ui.column():
            with ui.row().classes("w-full justify-center"):
                ui.button("Scrivi un Articolo", on_click=write)

            ui.label("Tutti gli Articoli").classes("w-full text-center text-2xl")
            self.load_articles()
