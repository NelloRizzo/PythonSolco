from nicegui import ui


class Header:

    _classes: str | None = None
    _title: str = "Welcome"
    _subtitle: str | None = None

    def __init__(
        self,
        title: str = "Welcome",
        subtitle: str | None = None,
        classes: str | None = None,
    ):
        self._classes = classes
        self._title = title
        self._subtitle = subtitle

    def out(self):
        with ui.header().classes(f"w-full {self._classes}"):
            ui.label(self._title).classes("w-full text-4xl text-center")
            if self._subtitle is not None:
                ui.label(self._subtitle).classes("w-full text-3xl text-center")
            with ui.row().classes("w-full justify-center"):
                ui.link("Home", target="/").classes(
                    "!no-underline text-white p-2 hover:bg-yellow-500 hover:rounded-xl"
                )
                ui.link("Articoli", target="/articles").classes(
                    "!no-underline text-white p-2 hover:bg-yellow-500 hover:rounded-xl"
                )
