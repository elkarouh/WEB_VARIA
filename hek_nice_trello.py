#!/usr/bin/env python3
from dataclasses import dataclass
from typing import Callable, Optional, Protocol
from nicegui import ui


###############################################################################
class Item(Protocol):
    title: str


class G:
    currently_dragged: Optional[Card] = None


class Column(ui.column):
    def __init__(
        self, name: str, on_drop: Optional[Callable[[Item, str], None]] = None
    ) -> None:
        super().__init__()
        with self.classes("bg-blue-grey-2 w-60 p-4 rounded shadow-2"):
            ui.label(name).classes("text-bold ml-1")
        self.name = name
        self.on("dragover.prevent", self.highlight)
        self.on("dragleave", self.unhighlight)
        self.on("drop", self.move_card)
        self.on_drop = on_drop

    def highlight(self) -> None:
        self.classes(remove="bg-blue-grey-2", add="bg-blue-grey-3")

    def unhighlight(self) -> None:
        self.classes(remove="bg-blue-grey-3", add="bg-blue-grey-2")

    def move_card(self) -> None:
        self.unhighlight()
        G.currently_dragged.parent_slot.parent.remove(G.currently_dragged)
        with self:
            Card(G.currently_dragged.item)
        self.on_drop(G.currently_dragged.item, self.name)
        G.currently_dragged = None


class Card(ui.card):
    def __init__(self, item: Item) -> None:
        super().__init__()
        self.item = item
        with self.props("draggable").classes("w-full cursor-pointer bg-grey-1"):
            ui.label(item.title)
        self.on("dragstart", self.handle_dragstart)

    def handle_dragstart(self) -> None:
        G.currently_dragged = self


##############################################################
@dataclass
class ToDo:
    title: str


def handle_drop(todo: ToDo, location: str):
    ui.notify(f'"{todo.title}" is now in {location}')


with ui.row():
    with Column("Next", on_drop=handle_drop):
        Card(ToDo("Simplify Layouting"))
        Card(ToDo("Provide Deployment"))
    with Column("Doing", on_drop=handle_drop):
        Card(ToDo("Improve Documentation"))
    with Column("Done", on_drop=handle_drop):
        Card(ToDo("Invent NiceGUI"))
        Card(ToDo("Test in own Projects"))
        Card(ToDo("Publish as Open Source"))
        Card(ToDo("Release Native-Mode"))

ui.run()
