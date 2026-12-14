from nicegui import ui
from blog import list_articles, publish, get_user

@ui.refreshable
def list():
    with ui.row().classes("justify-center w-full gap-2"):
        for article in list_articles():
            with ui.card().classes("w-fit"):
                ui.label(article.title).classes("font-bold")
                with ui.row().classes("justify-end gap-1 w-full text-xs"):
                    ui.label("di")
                    ui.label(article.author.username).classes("italic")


def salva_articolo(titolo: str, contenuto: str):
    publish(titolo, contenuto, get_user("nellorizzo@live.it"))
    list.refresh()

# Header
with ui.header().classes("bg-amber-500"):
    ui.label("Titolo").classes("text-3xl text-blue-500 font-serif")

# Body
ui.label("Benvenuto nel mio Blog").classes("text-2xl font-extralight font-bold")
ui.label("Questo è l'elenco degli articoli del blog")

list()

with ui.column():
    with ui.row():
        title = ui.input("Titolo")
    with ui.row():
        content = ui.textarea("Contenuto")
    with ui.row():
        ui.button("Salva l'articolo", on_click=lambda: salva_articolo(title.value, content.value))

# Footer
with ui.footer().classes("bg-amber-100"):
    ui.label("Creato durante il corso di Python nel 2026").classes(
        "text-xs text-gray-400"
    )

ui.run()
