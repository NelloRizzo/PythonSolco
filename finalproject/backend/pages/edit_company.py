from .page_template import PageTemplate
from ...datalayer import CitiesRepository, CompaniesRepository
from ..data.company import Company
from nicegui import ui


class EditCompany(PageTemplate):

    def __init__(
        self, company_id: int | None = None, page_title: str | None = None
    ) -> None:
        super().__init__(page_title)
        self._company_id = company_id
        self._cities = CitiesRepository()
        self._repo = CompaniesRepository()

    def _render_body(self):
        def save():
            if len(cf.value) != 16 and len(iva.value) != 11 and len(address.value) == 0:
                ui.notify("Dati errati", type="negative")
            else:
                company = Company(
                    name.value, iva.value, cf.value, address.value, "", city_id.value
                )
                self._repo.save(company)

        with ui.row().classes("w-10/12 justify-center m-auto"):
            with ui.row().classes("w-full justify-center"):
                ui.label("Anagrafica Azienda").classes("text-xl")
            with ui.row().classes("w-full justify-around"):
                name = ui.input("Denominazione").classes("w-full")
            with ui.row().classes("w-full justify-around"):
                cf = ui.input("Codice Fiscale").classes("flex-1")
                iva = ui.input("Partita IVA").classes("flex-1")
            with ui.row().classes("w-full justify-around"):
                address = ui.input("Indirizzo").classes("w-full")
            with ui.row().classes("w-full justify-around"):
                cap = ui.input("CAP")
                cities = self._cities.list_all()
                options = {c.id: c.city_and_province for c in cities}
                city_id = ui.select(options, label="Città").classes("flex-1")
            with ui.row().classes("w-full justify-around"):
                ui.button("Salva", on_click=save).classes("flex-1")
                ui.button("Annulla").classes("flex-1")
