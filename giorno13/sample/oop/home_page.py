from common_page import Page
from nicegui import ui
from banner import Banner
from counter import Counter

"""
HomePage si chiama CLASSE DERIVATA o SOTTOCLASSE

EREDITARIETA':
Capacità di una classe di "ereditare" caratteristiche
e comportamenti (attributi e metodi) di un'altra classe!
"""

class HomePage(Page):
    
    def _show_body(self):
        super()._show_body()
        with ui.row().classes("w-10/12 m-auto"):
            banner = Banner()
            banner.show_banner()
        counter = Counter()
        counter.show_counter()
            
            