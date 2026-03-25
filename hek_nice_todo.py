from nicegui import ui
from dataclasses import dataclass
from typing import List


@dataclass
class TodoItem:
    name: str
    parent: "TodoListComponent"
    done: bool = False
    @ui.refreshable
    def ui(self):
        with ui.row().classes('items-center'):
            ui.checkbox(value=self.done, on_change=self.ui.refresh).bind_value(self, 'done')
            ui.input(value=self.name).classes('flex-grow').bind_value(self, 'name')
            ui.button(on_click=lambda self=self: self.parent.remove(self), icon='delete').props('flat fab-mini color=grey')

class TodoListComponent:
    def __init__(self, title: str, items: List[TodoItem] = None):
        self.title = title
        if items:
            self.items = items
        else:
            self.items = []

    def view(self):
        with ui.card().classes('w-120 items-stretch'):
            ui.label(self.title).classes('text-semibold test-2xl')
            self.ui()
            add_input = ui.input('New item').classes('mx-12')
            add_input.on('keydown.enter', lambda: (self.add(add_input.value),
                                                   add_input.set_value('')))

    def add(self, name, done=False):
        self.items.append(TodoItem(name=name,parent=self))
        self.ui.refresh()

    def remove(self, item):
        self.items.remove(item)
        self.ui.refresh()

    @ui.refreshable
    def ui(self):
        #print(self.title, self.items) # when I mark a task from the first list as completed, there may be information from the second
        if not self.items:
            ui.label('List is empty.').classes('mx-auto')
            return
        done_items = sum(item.done for item in self.items)
        ui.linear_progress(done_items / len(self.items), show_value=False)
        with ui.row().classes('justify-center w-full'):
            ui.label(f'Completed {done_items}')
            ui.label(f'Remaining: {len(self.items) - done_items}')
        for item in self.items:
            item.ui()

with ui.row():
    todos = TodoListComponent('My Friday')
    todos.add('Order pizza', done=True)
    todos.add('New NiceGUI Release')
    todos.add('Clean the house')
    todos.add('Call mom')
    todos.view()

    todos_2 = TodoListComponent('My Monday')
    todos_2.add('Order pizza', done=True)
    todos_2.add('New NiceGUI Release')
    todos_2.add('Clean the house')
    todos_2.add('Call mom')
    todos_2.view()

ui.run()
