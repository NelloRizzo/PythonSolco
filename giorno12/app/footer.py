from nicegui import ui

class Footer:
    
    def out(self):
        with ui.footer().classes("w-full"):
            with ui.row().classes("w-full text-xs justify-center"):
                ui.html("&copy; 2026", sanitize=False)
                ui.label("Corso Python")