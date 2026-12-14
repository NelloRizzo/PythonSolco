from nicegui import ui

class Banner:
    
    def show_banner(self):
        with ui.row().classes("w-full p-5 bg-emerald-500 justify-center"):
            with ui.column().classes("w-full"):
                ui.label("Welcome!").classes("w-full text-xl text-center font-bold")
                ui.label("This is my new site").classes("w-full font-semibold text-center")