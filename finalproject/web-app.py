from .backend import HomePage, EditCompanyPage, CompaniesPage
from nicegui import ui

@ui.page("/")
def home_page():
    HomePage().render()
    
@ui.page("/companies")
def companies_page():
    CompaniesPage().render()
    
@ui.page("/edit-company")
def edit_company_page():
    EditCompanyPage().render()
    
ui.run()