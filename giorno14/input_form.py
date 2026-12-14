from nicegui import ui

with ui.header().classes("w-10/12 m-auto"):
    with ui.row().classes("w-full justify-center"):
        ui.label("Inserimento Dati").classes("text-xl")
    
with ui.row().classes("w-10/12 justify-center m-auto"):
    with ui.row().classes("w-full"):
        ui.input("Nome").classes("w-full")
    with ui.row().classes("w-full"):
        ui.input("Cognome").classes("w-full")
    with ui.row().classes("w-full"):
        ui.input("Data di nascita").classes("flex-1")
        ui.input("Sesso").classes("flex")
    with ui.row().classes("w-full justify-around"):
        ui.button("Invia").classes("flex-1")
        ui.button("Annulla").classes("flex-1")
        
ui.run()