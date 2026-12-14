from .page_template import PageTemplate
from nicegui import ui

class CompaniesPage(PageTemplate):
    
    def _render_body(self):        
        ui.link("Aggiungi", "/edit-company")