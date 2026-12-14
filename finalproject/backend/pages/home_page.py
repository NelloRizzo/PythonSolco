from .page_template import PageTemplate
from ...datalayer.repositories import (
    CitiesRepository,
    RegionsRepository,
    ProvincesRepository,
)
from nicegui import ui


class HomePage(PageTemplate):

    def __init__(self, page_title: str | None = None) -> None:
        super().__init__("Home Page")
        self._cities_repo = CitiesRepository()
        self._regions_repo = RegionsRepository()
        self._provinces_repo = ProvincesRepository()
        self._selected_region = 1
        self._selected_province = 1
        self._current_page = 1
        self._total_pages = 1

    @ui.refreshable_method
    def _region_changed(self):

        def refresh_cities():
            self._selected_province = sel_province.value
            self._province_changed.refresh()
            self._total_pages = round(
                self._cities_repo.total_cities(self._selected_province) / 20 + 0.5
            )
            self._current_page = 1

        provinces = self._provinces_repo.list_by_region(self._selected_region)
        options = {p.id: p.name for p in provinces}
        sel_province = ui.select(
            options, label="Provincia", value=provinces[0].id, on_change=refresh_cities
        ).classes("flex-1")
        self._selected_province = provinces[0].id
        self._total_pages = round(
            self._cities_repo.total_cities(self._selected_province) / 20 + 0.5
        )
        self._current_page = 1
        self._province_changed.refresh()

    @ui.refreshable_method
    def _province_changed(self):

        def next_page():
            if self._current_page < self._total_pages:
                self._current_page += 1
                update_page()

        def prev_page():
            if self._current_page > 1:
                self._current_page -= 1
                update_page()

        def first_page():
            self._current_page = 1
            update_page()

        def last_page():
            self._current_page = self._total_pages
            update_page()

        def update_page():
            self._province_changed.refresh()

        def change_page():
            self._current_page = current_page.value
            update_page()

        cities = self._cities_repo.list_by_province(
            self._selected_province, self._current_page - 1, 20
        )
        with ui.row().classes("w-full justify-center items-center"):
            ui.button(icon="first_page", on_click=first_page)
            ui.button(icon="arrow_back", on_click=prev_page)
            current_page = ui.number(
                label=None,
                min=1,
                max=self._total_pages,
                on_change=change_page,
                value=self._current_page,
            )
            ui.label(f"/ {self._total_pages}")
            ui.button(icon="arrow_forward", on_click=next_page)
            ui.button(icon="last_page", on_click=last_page)
        with ui.row().classes("w-full justify-between"):
            with ui.column().classes("w-full"):
                for city in cities:
                    ui.label(city.city_and_province)

    def _render_body(self):

        def refresh_provinces():
            self._selected_region = sel_region.value
            self._region_changed.refresh()

        with ui.row().classes("m-auto w-10/12 items-center justify-center"):
            with ui.column().classes("w-full"):
                ui.label("Città in Archivio").classes("w-full text-xl text-center")

                with ui.row().classes("w-full justify-between"):
                    regions = self._regions_repo.list()
                    self._selected_region = regions[0].id
                    options = {r.id: r.name for r in regions}
                    sel_region = ui.select(
                        options,
                        label="Regione",
                        on_change=refresh_provinces,
                        value=regions[0].id,
                    ).classes("flex-1")
                    self._region_changed()
            self._province_changed()
