from nicegui import ui

class Page:

    def show_page(self):
        self._show_header()
        self._show_body()
        
    def _show_body(self):
        pass

    def _show_header(self):
        with ui.row().classes("w-10/12 m-auto bg-amber-100 p-3 justify-center"):
            with ui.column():
                ui.label("Welcome in My Site").classes("w-full text-3xl text-center")
                with ui.row().classes("w-full justify-center"):
                    ui.link("Home", "/").classes(
                        "no-underline bg-blue-50 ps-2 pe-2"
                    )
                    ui.link("About", "/about").classes(
                        "no-underline bg-blue-50 ps-2 pe-2"
                    )
