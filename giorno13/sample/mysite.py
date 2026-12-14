from nicegui import ui

with ui.row():
    ui.label("Welcome in My Site")

with ui.row():
    ui.label("This is the content of my site")
    
with ui.row():
    ui.label("This is the footer of my site")
    
ui.run()