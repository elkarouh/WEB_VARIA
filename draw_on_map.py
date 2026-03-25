from nicegui import events, ui

def handle_draw(e: events.GenericEventArguments):
    match e.args['layerType']:
        case 'marker':
            m.marker(latlng=(e.args['layer']['_latlng']['lat'],
                         e.args['layer']['_latlng']['lng']))
        case 'polygon':
            m.generic_layer(name='polygon', args=[e.args['layer']['_latlngs']])
        case 'polyline':
            m.generic_layer(name='polyline', args=[e.args['layer']['_latlngs']])

draw_control = {
    'draw': {
        'polygon': True,
        'marker': True,
        'circle': True,
        'rectangle': True,
        'polyline': True,
        'circlemarker': True,
    },
    'edit': False,
}
m = ui.leaflet(center=(51.505, -0.09), zoom=13, draw_control=draw_control).style('height: 800px').style('width: 100%')
m.on('draw:created', handle_draw)

ui.run()

