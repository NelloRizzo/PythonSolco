from ..datalayer import Article
from ..utils import show_date
from nicegui import ui


def article_card(article: Article):
    with ui.card().classes("flex-1 rounded-2xl"):
        ui.label(article.title).classes(
            "w-full text-xl font-bold text-center whitespace-nowrap"
        )
        with ui.row().classes("w-full text-xs justify-end"):
            ui.label(show_date(article.date))
            ui.label(f"di {article.author.username}").classes("italic")
        ui.link("Leggi", f"/article/{article.id}").classes("w-full text-right")
