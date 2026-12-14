from common_page import Page
from home_page import HomePage
from nicegui import ui


@ui.page("/")
def home_page():
    home = HomePage()
    home.show_page()


@ui.page("/about")
def about_page():
    about = Page()
    about.show_page()


ui.run()
