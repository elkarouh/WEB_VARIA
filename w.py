from nicegui import ui, Client
import asyncio

@ui.page('/')
async def page(client: Client):
    m = ui.leaflet(zoom=7)
    polygon = m.generic_layer(name='polygon', args=[[(0, 4), (1, 2), (3, 3)]])
    await m.initialized() 
    bounds = await polygon.run_method('getBounds')
    print(f"{bounds=}")
    m.run_map_method('fitBounds', [[bounds['_southWest'], bounds['_northEast']]])

ui.run()
