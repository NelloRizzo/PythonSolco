from ..page import Page
from ..datalayer import get_article
from nicegui import ui


class ReadArticle(Page):

    def __init__(self, articleId: int):
        super().__init__()
        self._articleId = articleId

    def _body(self):
        super()._body()

        def back():
            ui.navigate.to("/articles")

        article = get_article(self._articleId)
        with ui.row().classes("w-1/4 justify-center"):
            with ui.column().classes("align-middle w-full"):
                ui.label(article.title).classes("text-xl font-bold text-center w-full")
                with ui.row().classes("w-full text-xs text-right justify-end"):
                    ui.label(article.date.strftime("%d-%m-%y")).classes("m-0 p-0")
                    ui.label(article.author.username).classes("m-0 p-0 italic")
                ui.label(article.content).classes("mt-2 text-justify w-full")
            ui.separator()
            ui.button("Torna all'elenco", on_click=back).classes("mt-2")
