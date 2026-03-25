import folium
from nicegui import ui

with ui.card():
    map_width = 600
    map_height = 300
    m = folium.Map(location=[32.3, 295.21], width=map_width, height=map_height)
    m.get_root().width = f"{map_width}px"
    m.get_root().height = f"{map_height}px"
    iframe = m.get_root()._repr_html_()
    ui.html(iframe).classes("w-full h-full")

ui.run()
