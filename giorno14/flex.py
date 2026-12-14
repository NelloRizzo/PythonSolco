from nicegui import ui

def main():
    with ui.row():
        with ui.column():
            for i in range(1,7):
                with ui.row():
                    ui.label(f"Paragrafo n. {i}")

def aside():
    with ui.row():
        ui.label("Informazioni a latere")
        
with ui.header():
    ui.label("Intestazione di Pagina")
    
with ui.row().classes("w-full"):
        main()
        aside()

with ui.footer():
    ui.label("Pie' di pagina")
    
ui.run()