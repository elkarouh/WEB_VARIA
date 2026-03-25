import asyncio
from nicegui import ui
from hek_map_utils import GeoPoint

async def on_map_init(polygon):
    bounds = await polygon.run_method("getBounds")
    print(f"{bounds=}")


@ui.page('/')
async def page(client):
    p1=GeoPoint(0,4)
    p2=GeoPoint(1,2)
    p3=GeoPoint(3,5)
    m=ui.leaflet(center=p2, zoom=1).style('height: 800px').style('width: 100%')
    m.marker(latlng=m.center)
    m.marker(latlng=p1)
    m.marker(latlng=p2)
    m.marker(latlng=p3)
    polygon=m.generic_layer(name='polygon',args=[[p1,p2,p3]])
    await client.connected()
    await asyncio.sleep(1)
    m.run_map_method('fitBounds', [p1, p2, p3])
    if 0: # THIS DOESN'T WORK (issue opened)
        bounds = await polygon.run_method('getBounds')
        print(f'{bounds=}')
ui.run()
