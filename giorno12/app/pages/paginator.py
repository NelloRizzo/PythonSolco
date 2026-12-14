from nicegui import ui
from collections.abc import Callable

PaginatorCallback = Callable[[], None] | None


def show_paginator(
    count: int,
    page_size: int,
    page_number: int,
    on_prev: PaginatorCallback = None,
    on_next: PaginatorCallback = None,
):
    def button_prev_pressed():
        if on_prev is not None:
            on_prev()
        
    def button_next_pressed():
        if on_next is not None:
            on_next()
            
    total_pages = count // page_size + 1
    is_first = page_number == 0
    is_last = page_number == total_pages - 1
    with ui.row().classes("w-full justify-center"):
        prev = ui.button("<<").on_click(button_prev_pressed)
        prev.enabled = not is_first
        ui.label(f"{page_number+1}/{total_pages}").classes("self-center")
        next = ui.button(">>").on_click(button_next_pressed)
        next.enabled = not is_last
