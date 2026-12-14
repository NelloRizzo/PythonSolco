from ..page import Page
from ..datalayer import publish, get_user

from nicegui import ui


class ArticleEditPage(Page):
    def _body(self):
        super()._body()

        def write():
            publish(title.value, content.value, get_user("nellorizzo@live.it"))
            back()

        def back():
            ui.navigate.to("/articles")

        with ui.row().classes("w-6/12"):
            with ui.column().classes("w-full"):
                title = ui.input("Titolo").classes("w-full")
                content = ui.textarea("Contenuto").classes("w-full")
                with ui.row().classes("justify-center w-full"):
                    ui.button("Pubblica", on_click=write)
                    ui.button("Annulla", on_click=back)
