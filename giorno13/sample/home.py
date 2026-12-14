from nicegui import ui
from about import about
from common import header

def home():
    header()
    
    with ui.row():
        ui.label("This is the Home Page")
        
    with ui.row():
        ui.label("This is the footer of my site")

@ui.page("/")
def home_page():
    home()
    
@ui.page("/about")
def about_page():
    about()

ui.run()
