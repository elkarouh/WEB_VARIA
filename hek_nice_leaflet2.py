from nicegui import ui, Client

from nicegui.elements.leaflet import Leaflet
from nicegui.elements.leaflet_layer import Layer
from typing import Callable

import asyncio

MAP_INIT_EVENT = "init"
LAYER_ADD_EVENT = "map-layeradd"

class AwaitableMap:
    def __init__(self, map: Leaflet, on_ready: Callable | None = None):
        self._map_task = asyncio.create_task(self._await_map_ready(map))
        map.on(LAYER_ADD_EVENT, self._handle_layer_ready)
        self.on_ready = on_ready
        self._map_ready_event = asyncio.Event()
        self._layer_ready_events = {}  # asyncio.Event for each layer, indexed by layer.id
        self._layer_tasks = []  # holds _await_layer_ready tasks
        if self.on_ready:
            self._ready_task = asyncio.create_task(self._auto_ready())  # task to call self.on_ready

    @classmethod
    def create(cls, map: Leaflet, on_ready: Callable | None = None) -> tuple[Leaflet, "AwaitableMap"]:
        """Wrap a Leaflet map in an awaitable object.

        :param map: the Nicegui leaflet element to wrap
        :param on_ready: async function called when map and all layers are ready

        :return: tuple of the map object (+event handler added) and this AwaitableMap object
        """
        awaitable_map = cls(map, on_ready)
        return (map, awaitable_map)

    def add_layer(self, layer: Layer) -> Layer:
        """Adds the layer to the waiting list.

        :param layer: Leaflet.Layer subclass instance (eg, generic_layer, tile_layer, marker)
            NOTE: layer is only added to the AwaitableMap if it has an id attribute
        :return: the layer instance initially passed in
        """
        if hasattr(layer, "id") and layer.id:
            self._layer_tasks.append(asyncio.create_task(self._await_layer_ready(layer)))
        return layer

    async def ready(self) -> None:
        """Await the map and any added layers to load.

        In your code, either await ready() *or* pass an on_ready callback to create()."""
        await asyncio.gather(*self._layer_tasks, self._map_task)

    async def _await_map_ready(self, map: Leaflet):
        map.on(MAP_INIT_EVENT, self._map_ready_event.set)
        await self._map_ready_event.wait()

    async def _await_layer_ready(self, layer: Layer):
        self._layer_ready_events[layer.id] = asyncio.Event()
        await self._layer_ready_events[layer.id].wait()

    def _handle_layer_ready(self, e):
        layer_id = e.args.get("id", None)
        if layer_id and layer_id in self._layer_ready_events:
            self._layer_ready_events[layer_id].set()

    async def _auto_ready(self):
        await self.ready()
        await self.on_ready()  # type: ignore


@ui.page("/")
async def page(client: Client):

    await client.connected()

    # first method, using awaitable_map.on_close():
    #
    async def on_map_and_polygon_ready():
        se_gb = [(50.5, -0.7), (51.5, 1.2)]
        mbounds = await m.run_map_method("getBounds")
        print(f"map bounds 1: {mbounds}")
        pbounds = await m.run_layer_method(polygon.id, "getBounds")
        print(f"polygon bounds 1: {pbounds}\n")
        m.run_map_method("fitBounds", se_gb, {"maxZoom": 10})

    p1 = (0, 4)
    p2 = (1, 2)
    p3 = (3, 3)
    london = (51.505, -0.09)

    (m, awaitable_m) = AwaitableMap.create(
        ui.leaflet(center=london).style("height: 300px;"),
        on_ready=on_map_and_polygon_ready,
    )
    polygon = awaitable_m.add_layer(m.generic_layer(name="polygon", args=[[p1, p2, p3]]))

    #
    await asyncio.sleep(1)  # demo with a bit of delay
    #

    # second method, awaiting awaitable_map.ready():
    #

    p4 = (41, 2)
    p5 = (42, -2)
    p6 = (43, 0)

    (m2, awaitable_m2) = AwaitableMap.create(ui.leaflet(center=p5).style("height: 300px;"))
    polygon2 = awaitable_m2.add_layer(m2.generic_layer(name="polygon", args=[[p4, p5, p6]]))

    await awaitable_m2.ready()

    mbounds2 = await m2.run_map_method("getBounds")
    print(f"map bounds 2: {mbounds2}")
    pbounds2 = await m2.run_layer_method(polygon2.id, "getBounds")
    print(f"polygon bounds 2: {pbounds2}")
    m2.run_map_method("fitBounds", [p4, p6], {"maxZoom": 10})

ui.run()
