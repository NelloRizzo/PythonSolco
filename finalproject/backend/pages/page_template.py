from nicegui import ui

class PageTemplate:
    
    def __init__(self, page_title: str | None = None) -> None:
        self._page_title = page_title
            
    def render(self):
        if self._page_title is not None:
            ui.page_title(self._page_title)
        self._render_header()
        self._render_body()
        self._render_footer()
        
    def _render_menu(self):
        with ui.row().classes("w-full items-center justify-center"):
            ui.link("Home", "/")
            ui.link("Aziende", "/companies")
    
    def _render_header(self):
        with ui.header(elevated=True).classes('m-auto items-center justify-between bg-blue-600 text-white w-10/12'):
            with ui.row().classes("w-full justify-center"):
                with ui.column().classes("items-center"):
                    ui.label("Gestione Aziende").classes("text-3xl")
                    ui.label("Gestione Anagrafiche Aziendali").classes("text-2xl")
                    self._render_menu()
    
    def _render_body(self):
        ui.label("Placeholder for body")            
    
    def _render_footer(self):
        pass
            