from nicegui import ui

class Counter:
    _start: int = 10
    _end: int = 20
    
    @ui.refreshable_method
    def count(self):
        with ui.column():
            for i in range(self._start, self._end):
                ui.label(str(i))
                
    def show_counter(self):

        def refresh():
            self._start = int(start.value)
            self._end = self._start + 10
            self.count.refresh()
        
        with ui.row().classes("w-full justify-center"):
            start = ui.input("Start", value="10")
            ui.button("Conta", on_click=refresh)
        with ui.row().classes("w-full justify-center"):
            self.count()