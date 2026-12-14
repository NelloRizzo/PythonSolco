from nicegui import ui
from common import header

def about():
    with ui.row():
        ui.label("This is the About Page")

    header()
        
        
    with ui.row():
        ui.label("This is the footer of my site")
    
