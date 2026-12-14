from .header import Header
from .footer import Footer

from nicegui import ui

class Page:
    
    def __init__(self):
        self._header = Header(title="Il Mio Blog", subtitle="Prodotto durante il Corso Python")
        self._footer = Footer()
        
    def _body(self):
        pass
    
    def out(self):
        self._header.out()
        with ui.row().classes("w-full justify-center"):
            self._body()
        self._footer.out()
        