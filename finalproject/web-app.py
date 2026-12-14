from .backend import HomePage
from nicegui import ui

@ui.page("/")
def home_page():
    HomePage().render()
    
ui.run()