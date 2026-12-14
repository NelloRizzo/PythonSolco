from nicegui import ui


def header():
    with ui.row().classes("w-10/12 m-auto bg-amber-100 p-3 justify-center"):
        with ui.column():
            ui.label("Welcome in My Site").classes("w-full text-3xl text-center")
            with ui.row().classes("w-full justify-center"):
                ui.link("Home", "/").classes(
                    "no-underline bg-amber-500 p-2 rounded-3xl text-white"
                )
                ui.link("About", "/about").classes(
                    "no-underline bg-amber-500 p-2 rounded-3xl text-white"
                )
