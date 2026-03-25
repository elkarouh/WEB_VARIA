#!/usr/bin/env python3.10
# -*- coding: iso-8859-1 -*-
"""
Take a look at hek_node_editor.py+ hek_ffmpeg.py
"""
from py2html import Builder, SELFCLOSING, py2html
from hek_htmx import ParentElement
from pscript import py2js
from rich import print
from hek_map_utils import Vector, Position
@py2html
def CustomComponent(xml, component_name): # xml argument is a placeholder, will be replaced by own Builder in the decorator
    xml.script(f"""
class CustomMessage extends HTMLElement {{
    connectedCallback() {{
        const category = this.getAttribute("category");
        const message = this.getAttribute("message");
        this.innerHTML = `<h2>${{category}} ${{message}} my very first Custom Element!</h2>`;
    }}
  }};
  customElements.define("{component_name}", CustomMessage);
""")
if 0:
    print("CUSTOM COMPONENT=",CustomComponent(component_name="custom-message")) # the first argument is a dummy for 'xml'
    raise SystemExit
####################################################################################################
# see https://codepen.io/osublake/embed/OxWjgq/4c3752574267b3a986cb8eee7ccb8c81?height=450&name=cp_embed_1&slug-hash=4c3752574267b3a986cb8eee7ccb8c81&tab-bar-color=%23222&user=osublake
class LeaderLine:
    def __init__(self, xml, start_node, end_node, start_slot, end_slot, **options):
        xml.line(visibility="hidden", class_="connection", start_node=start_node, end_node=end_node, start_slot=start_slot, end_slot=end_slot, **options)
class InputPort:
    def __init__(self,xml, name, position):
        px,py= position
        with xml.g:
            with xml.g(class_="port"):
                xml.circle(SELFCLOSING,id=name, class_="port-outer",style="fill: #777777;", cx=px, cy=py, r=7.5)
                xml.circle(SELFCLOSING,class_="port-inner",style="fill: #202020;", cx=px, cy=py, r=5)
                xml.circle(SELFCLOSING,class_="port-scrim",style="fill: transparent;", cx=px, cy=py, r=7.5)
            xml.text(name.replace('_',' '),class_="port-label",style="font-size: 12px; fill: #fff;text-anchor: start;", x=px+13, y=py+4)

class OutputPort:
    def __init__(self,xml, name, position):
        px,py= position
        with xml.g:
            with xml.g(class_="port",visibility="hidden"):
                xml.circle(SELFCLOSING,id=name,class_="port-outer",style="fill: #777777;", cx=px, cy=py, r=7.5)
                xml.circle(SELFCLOSING,class_="port-inner",style="fill: #202020;", cx=px, cy=py, r=5)
                xml.circle(SELFCLOSING,class_="port-scrim",**{ "data-clickable":"false"},style="fill: transparent;", cx=px, cy=py, r=7.5)
            xml.text(name.replace('_',' '),class_="port-label", style="font-size: 12px; fill: #fff;text-anchor: end;",x=px-13, y=py+4)

class DraggableNode:
    def __init__(self,xml, name, seq_number, position, node_width=204, node_height=128):
        px,py=position
        with xml.g(id=name,class_="draggable", style="cursor: move;"):
            # Node background
            xml.rect(SELFCLOSING,class_="node-background", style="fill: #1a1c1d",width=node_width, height=node_height, x=px, y=py, rx=6, ry=6)
            # Node header
            with xml.g(class_="node-header", style="fill: #426D92"):
                header_height=40
                xml.rect(SELFCLOSING, x=px+2, y=py+2 ,width=node_width-4, height=header_height, rx=4, ry=4)
                xml.rect(SELFCLOSING, x=px+2, y=py+6 ,width=node_width-4, height=header_height-4)
                xml.text(name.replace('_',' '),class_="header-title", style="font-size: 20px; fill: #fff; text-anchor: middle;", x=px+node_width/2, y=py+header_height-10)
            with xml.g(class_="node-content", style="fill: #3C3C3C;"):
                py_content=py+header_height
                xml.rect(SELFCLOSING, x=px+2, y=py_content+4 ,width=node_width-4, height=node_height-header_height-6, rx=4, ry=4)
                xml.rect(SELFCLOSING, x=px+2, y=py_content+4 ,width=node_width-4, height=node_height-header_height-6-5)
                with xml.g(class_="inputs"):
                    InputPort(xml,f"input_{seq_number*3+1}",(px+15,py_content+20))
                    InputPort(xml,f"input_{seq_number*3+2}",(px+15,py_content+20+25))
                    InputPort(xml,f"input_{seq_number*3+3}",(px+15,py_content+20+50))
                with xml.g(class_="outputs handle"):
                    OutputPort(xml,f"output_{seq_number*3+1}",(px+node_width-15,py_content+20))
                    OutputPort(xml,f"output_{seq_number*3+2}",(px+node_width-15,py_content+20+25))
                    OutputPort(xml,f"output_{seq_number*3+3}",(px+node_width-15,py_content+20+50))
# see https://jsfiddle.net/8pn7fqmg/
# rectHandle = handle.getBoundingClientRect(),
# rectElm1 = elm1.getBoundingClientRect(),
# boundElm1 = {
#   minLeft: rectElm1.left - rectHandle.width,
#   maxLeft: rectElm1.right,
#   minTop: rectElm1.top - rectHandle.height,
#   maxTop: rectElm1.bottom
# },
# drgHandle = PlainDraggable(handle, {
#     onMove: function(newPosition) {
#       line.position().show();
#       isConnected = newPosition.left >= boundElm1.minLeft &&
#         newPosition.left <= boundElm1.maxLeft &&
#         newPosition.top >= boundElm1.minTop &&
#         newPosition.top <= boundElm1.maxTop;
#       mClassList(elm1).toggle('hover', isConnected);
#     },
#     onDragEnd: function() {
#       if (isConnected) { // Done
#         line.setOptions({
#           end: elm1,
#           endPlug: 'arrow1'
#         });
#         this.element.style.display = 'none';
#         this.disabled = true;
#       } else { // Reset
#         line.hide('none');
#         this.left = defaultLeft;
#         this.top = defaultTop;
#       }
#       mClassList(elm1).remove('hover');
#     }
#   });
###########################################################################
def ForeignObject(xml, px, py, width, height):
    return xml.foreignObject(x=px, y=py, width=width, height=height)

CM=37.79527559
class CoordinatesSystem(ParentElement):
    def __init__(self, xml, offset_px, offset_py, width, height, x_min, x_max, y_min, y_max, grid_step_size=1):
        self.offset_px=offset_px
        self.offset_py=offset_py
        self.width=width
        self.height=height
        self.grid_step_size=grid_step_size
        self.x_min=x_min
        self.x_max=x_max
        self.y_min=y_min
        self.y_max=y_max
        self.xScale= width/(x_max-x_min)
        self.yScale= height/(y_max-y_min)
        self.xml=xml
        super().__init__(xml, 'svg',
                                width=f"{width}",
                                height=f"{height}",
                                transform=f"translate({offset_px}, {offset_py})",
                                viewbox=f"{-G.pad} {-G.pad * 0.6} {width + 1.6 * G.pad} {height + 1.6 * G.pad}",
                                xmlns="http://www.w3.org/2000/svg",
                                style=f"background: aquamarine; border-radius: 8px;")
    def x_to_px(self,x):
        return self.offset_px + (x-self.x_min)*self.xScale
    def y_to_py(self, y):
        return self.offset_py+ self.height-(y-self.y_min)*self.yScale
    def xy_to_pxpy(self, position):
        return Position(self.x_to_px(position.x),self.y_to_py(position.y))
    def px_to_x(self, px):
        return self.x_min+(px-self.offset_px)/self.xScale
    def py_to_y(self, py):
        return (self.height+self.offset_py-py)/self.yScale+self.y_min
    def draw_axes(self):
        Arrow(self.xml, from_=Position(self.x_to_px(0),self.y_to_py(0)),to= Position(self.x_to_px(self.x_max), self.y_to_py(0))) # the x-axis
        Arrow(self.xml, from_=Position(self.x_to_px(0),self.y_to_py(0)),to= Position(self.x_to_px(0),self.y_to_py(self.y_max))) # the y-axis
        DrawText(self.xml, text= "x-axis", position=Position(self.x_to_px(self.x_max)-20, self.y_to_py(0)-20))
        DrawText(self.xml, text= "y-axis", position=Position(self.x_to_px(0)+20, self.y_to_py(self.y_max)+20))
    def draw_grid(self):
        step_size = self.grid_step_size
        color = G.colors['gray']
        fill = G.colors['light']
        gridid = f"grid-{step_size}-{color}-{fill}-{self.width}-{self.height}-{self.xScale}-{self.yScale}"
        w = step_size * self.xScale
        h = step_size * self.yScale
        big = max(h,w)
        flipV = f"transform: scaleY(-1); transform-origin: 0 {self.height/2}px;"
        with self.xml.defs:
            with self.xml.pattern(id="smallGrid", width=w, height=h, patternUnits="userSpaceOnUse"):
                self.xml.path(d=f"M {w} 0 L 0 0 0 {h}",
                    fill=fill,
                    stroke=color,
                    **{"stroke-width":"0.5"})
            with self.xml.pattern(id=gridid, width=self.width, height=self.height, patternUnits="userSpaceOnUse"):
                self.xml.rect(width=self.width,height=self.height, fill="url(#smallGrid)")
                self.xml.path(d=f"M {self.width} 0 L 0 0 0 {self.height}",
                        fill="none",
                        stroke=color,
                        **{"stroke-width":"0.5"})
        self.xml.rect(width=self.width,height=self.height,fill=f"url(#{gridid})", style=flipV)
    def draw_units(self):
        ...
    def draw_coordinates(self, position, color=None):
        pos=self.xy_to_pxpy(position)
        width = 1
        dashed = True
        fontsize = "small"
        Line(self.xml, from_=Position(pos.x, self.height), to= pos, width=width, dashed=dashed, color=color)
        Line(self.xml, from_=Position(0, pos.y), to= pos, width=width, dashed=dashed, color=color)
        Label(self.xml, text=f"{position.x:.1f}", position=Position(pos.x, self.height+12), color=color, fontsize=fontsize)
        Label(self.xml, text=f"{position.y:.1f}", position=Position(-12, pos.y), color=color, fontsize=fontsize)
    def draw_line(self,from_, to, label=None, width=1.75, dashed=False, color=None, axis=False):
        fr=self.xy_to_pxpy(from_)
        to=self.xy_to_pxpy(to)
        Line(self.xml, fr, to, label=label, width=width, dashed=dashed, color=color)
        if axis:
            self.draw_coordinates(position=to, color=color)
    def draw_arrow(self,from_, to, label=None, width=1.75, dashed=False, color=None, axis=False):
        fr=self.xy_to_pxpy(from_)
        to=self.xy_to_pxpy(to)
        Arrow(self.xml, fr, to, label=label, width=width, dashed=dashed, color=color)
        if axis:
            self.draw_coordinates(position=to, color=color)
    def draw_point(self, position, label=None, color=None, axis=False):
        pos=self.xy_to_pxpy(position)
        Point(self.xml, pos, label=label, color=color)
        if axis:
            self.draw_coordinates(position, color=color)

class G:
    dark=False
    colors = {
        'light': 'black' if dark else 'white',
        'gray': 'gray' if dark else '#ccc',
        'dark': 'dark' if dark else '#aaa',
        'black': 'white' if dark else '#000'
    }
    pad=30
    sizes = {'tiny': 8, 'small': 8, 'normal': 10, 'large': 12}
    fontsizes = {'tiny': 12, 'small': 12, 'normal': 16, 'large': 20}
    strokesizes = {'tiny': 0, 'small': 1, 'normal': 1.75, 'large': 2}
    global_id=0
class DrawText:
    def __init__(self, xml, text, position, fontsize="normal", width=None):
        px,py= self.position=position
        color = G.colors['dark']
        if not text:
            return ""
        if not width:
            width = len("m" + text) * G.sizes[fontsize]
        px = max(-G.pad+1+ width/2, px)
        py = py + 1
        font = f"normal {G.fontsizes[fontsize]}px sans-serif"
        style = f"dominant-baseline: middle; text-anchor: middle; font: {font}"
        xml.text(text,x=px, y=py, width=width, fill=color, style=style)
class Label:
    def __init__(self, xml, text, position, fontsize=None, width=None, height=None, color=None):
        px,py= self.position= position
        if not text:
            return ""
        if not fontsize:
            fontsize = "normal"
        if not width:
            width = len("m" + str(text)) * G.sizes[fontsize]
        if not height:
            height = G.sizes[fontsize] * 2.1
        if not color:
            color = G.colors['black']
        px = max(-G.pad + 1, px-width/2)
        py = py-height/2
        stroke_size=f"{G.strokesizes[fontsize]}"
        xml.rect(x=px, y=py, width=width, height=height,
              fill="#fffd",
              stroke=color,
              rx=5,
              **{"stroke-width":stroke_size})
        DrawText(xml,text, position, fontsize=fontsize, width=width)
class Line:
    def __init__(self, xml, from_, to, label=None, width=1.75, dashed=False, color=None):
        self.to=to
        self.fr=from_
        if color is None:
            color = G.colors['black']
        if dashed:
            dashed="5,3"
        self.draw_line(xml, width, color, dashed)
        if label:
            # Calculate label position (midpoint)
            label_x = (to[0] + from_[0]) / 2
            label_y = (to[1] + from_[1]) / 2
            Label(xml, text=label, color=color, position=Position(label_x,label_y))

    def draw_line(self,xml,width, color, dashed):
        # Convert line coordinates to pixel values
        px1,py1= self.fr[0], self.fr[1]
        px2,py2= self.to[0], self.to[1]
        xml.line(**{"x1":px1, "y1":py1, "x2":px2, "y2":py2, "stroke":color, "stroke-width":width, "stroke-dasharray":dashed})
class Arrow(Line):
    def draw_line(self,xml,width, color, dashed):
        # Convert vector coordinates to pixel values
        px1,py1= self.fr[0], self.fr[1]
        # Adjust vector length to account for arrow head
        arr_size = 10 # arrow head size
        diff_vector=(self.to-self.fr).shortened_by(2*arr_size)
        # Calculate end point of the vector
        self.to=self.fr+diff_vector
        px2,py2= self.to.x, self.to.y
        # Generate a unique identifier for the vector element
        global_id = G.global_id
        G.global_id += 1
        with xml.defs:
            with xml.marker(id=f"h-{global_id}", markerWidth="10", markerHeight="5", refY="2.5", orient="auto"):
               xml.polygon(points=f"0 0, {arr_size} 2.5, 0 5", fill=color)
        xml.line(x1=px1, y1=py1, x2=px2, y2=py2, stroke=color,**{"stroke-width":width, "marker-end":f"url(#h-{global_id})"})
class Point:
    def __init__(self, xml, position, label=None, color=None):
        px,py= self.position=position
        xml.circle(cx=px, cy=py, r=4, fill=color)
        if label:
            Label(xml, text=label, color=color, position=Position(px,py-20))

class Circle:
    def __init__(self, xml, position, radius, label=None, color=None, width=None):
        px,py= self.position=position
        if not color:
            color = colors['black']
        if not width:
            width = 2
        xml.ellipse(cx=px, cy=py, rx=radius, ry=radius,
            fill="none", stroke=color, **{"stroke-width":width,"path-length":"1px"})
        if label:
            Label(xml, text=label, position=position, color=color)

def main():
    with Builder() as xml:
        with xml.html:
            with xml.head:
                xml.link(SELFCLOSING,href="#", rel="shortcut icon") # avoid favicon error
                xml.script(src="plain-draggable.min.js")
                xml.script(src="leader-line.min.js")
                @py2js
                def JAVASCRIPT():
                  class DraggableNode:
                    def __init__(self,nodeEl):
                      node=PlainDraggable(nodeEl, dict(onMove=self.onMove, onDragEnd=self.onDragEnd,onDragStart=self.onDragStart,contains=self.contains))
                      console.log(node.element.id+": "+JSON.stringify(node.rect))
                      #node.containment = dict(left=-800, top=-800, width="100%", height="100%")
                      self.connections= [] # the connections in which this node participates
                      if False:
                          rectElm1 = nodeEl.getBoundingClientRect()
                          rectHandle = handle.getBoundingClientRect()
                          self.boundElm1 = dict(
                             minLeft=rectElm1.left - rectHandle.width,
                             maxLeft=rectElm1.right,
                             minTop=rectElm1.top - rectHandle.height,
                             maxTop=rectElm1.bottom
                           )
                    def contains(self, handle, position):
                        return (position.left >= self.boundElm1.minLeft and
                            position.left <= self.boundElm1.maxLeft and
                            position.top >= self.boundElm1.minTop and
                            position.top <= self.boundElm1.maxTop)
                    def onDragStart(self):
                      for conn in self.connections:
                        conn.dash=True
                    def onDragEnd(self):
                      for conn in self.connections:
                        conn.dash=False
                    def onMove(self):
                      for conn in self.connections:
                        conn.position()
                  my_draggable_nodes={}
                  for currentElement in document.getElementsByClassName('draggable').values():
                    my_draggable_nodes[currentElement.id]=DraggableNode(currentElement)
                  for currentElement in document.getElementsByClassName('connection').values():
                    attributes=currentElement.attributes
                    #attribute_names=currentElement.getAttributeNames()
                    #RawJS("for (const name of attribute_names) {const value=currentElement.getAttribute(name);console.log(name,value)};")
                    start_slot_id=currentElement.getAttribute('start-slot')
                    end_slot_id=currentElement.getAttribute('end-slot')
                    line = LeaderLine(document.getElementById(start_slot_id), document.getElementById(end_slot_id))
                    options={}
                    for attr in attributes.values():
                        if attr.name not in ("start-node","end-node","start-slot","end-slot","visibility","class"):
                            attr_name=attr.name # Fix javascript losing case of attributes !!!!
                            if attr.name=='endsocket':
                                attr_name='endSocket'
                            elif attr.name=='startsocket':
                                attr_name='startSocket'
                            elif attr.name=='startplug':
                                attr_name='startPlug'
                            elif attr.name=='endplug':
                                attr_name='endPlug'
                            elif attr.name=='startplugsize':
                                attr_name='startPlugSize'
                            elif attr.name=='endplugsize':
                                attr_name='endPlugSize'
                            elif attr.name=='endplugoutline':
                                attr_name='endPlugOutline'
                            #alert(attr_name+" = "+attr.value)
                            if attr_name=='size':
                                line.size=attr.value
                                console.log("99999999999999999999999 "+attr.value)
                                options[attr_name]=attr.value
                            elif attr_name=='startPlugSize':
                                line.startPlugSize=attr.value
                            elif attr_name=='endPlugSize':
                                line.endPlugSize=attr.value
                            elif attr_name=='outline':
                                line.outline=True
                            elif attr_name=='startPlugOutline':
                                line.startPlugOutline=True
                            elif attr_name=='endPlugOutline':
                                line.endPlugOutline=True
                            else:
                                options[attr_name]=attr.value
                                #Object.assign({}, options, {attr_name: attr.value})
                    console.log(options)
                    console.log("line size= "+line.size)
                    line.setOptions(options)
                    start_node_id=currentElement.getAttribute('start-node')
                    end_node_id=currentElement.getAttribute('end-node')
                    start_node=document.getElementById(start_node_id)
                    end_node=document.getElementById(end_node_id)
                    my_draggable_nodes[start_node_id].connections.append(line)
                    my_draggable_nodes[end_node_id].connections.append(line)
                  def onClick():
                    alert("HELLO")
                  Process_4.addEventListener('click', onClick)
                xml.script(JAVASCRIPT)
                xml.script('window.addEventListener("load", JAVASCRIPT)')
            with xml.body(style="overflow: hidden; background: #1a1a1a;"):
                if 0:
                    svg_main(xml)
                else:
                    with CoordinatesSystem(xml, 0*CM,0*CM,width=20*CM, height=20*CM,  x_min=0, x_max=10, y_min=0, y_max=10, grid_step_size=1) as CS:
                        if 0:
                            px=CS.x_to_px(5)
                            x=CS.px_to_x(px)
                            py=CS.y_to_py(8)
                            y=CS.py_to_y(py)
                            assert int(x)==5
                            assert int(y)==8
                            print(px,py,x,y)
                            raise SystemExit
                        CS.draw_axes()
                        #CS.draw_grid()
                        #first=Arrow(xml, label="a", color="red", from_=Position(0,0), to=Position(6,8), axis=False)
                        #second=Arrow(xml, label="b", from_=Position(0,0), to=Position(8,4), axis=True)
                        #Arrow(xml, label="c", color="blue", from_=first.to, to=second.to, axis=True)
                        CS.draw_point(position=Position(9,9), label="point", color="green")
                        CS.draw_point(position=Position(4,2), label="c", color="blue")
                        CS.draw_point(position=Position(6,5), label="d", color="black",axis=True)
                        CS.draw_point(position=Position(8,8), label="e", color="red", axis=True)
                        CS.draw_line(label="line", from_=Position(0,0), to=Position(4,8))
                        CS.draw_arrow(label="vector", from_=Position(0,0),to=Position(8,4))



    ######
    output_filename=__file__+".html"
    with open(output_filename, encoding="iso-8859-1", mode="w") as output_file:
        output_file.write(str(xml))
    from http.server import HTTPServer, CGIHTTPRequestHandler
    import os, webbrowser, threading
    # Start the server in a new thread, so that we can open the browser in the main thread
    port = 8081
    def start_server(path, port=8081):
        os.chdir(path)
        httpd = HTTPServer(('', port), CGIHTTPRequestHandler)
        httpd.serve_forever()
    threading.Thread(name='daemon_server',
                      target=start_server,
                      args=('.', port),
                      daemon=False # Set daemon to false so it will be killed once the main thread is dead.
                      ).start()
    webbrowser.open(
        f"http://localhost:{port}/{os.path.basename(output_filename)}", new=2, autoraise=True)

def svg_main(xml):
    with xml.svg(id="svg", style="position: fixed;width: 100%;height: 100%;font-family: Arial, sans-serif;"):
        CM=37.79527559
        DraggableNode(xml,"Process_1",0, (0,0))
        DraggableNode(xml,"Process_2",1, (10*CM,5*CM))
        DraggableNode(xml,"Process_3",2, (10*CM,0*CM))
        DraggableNode(xml,"Process_4",3, (10*CM,10*CM))
        LeaderLine(xml, "Process_1","Process_2", "output_3", "input_4",
                size= 6,
                color= "green",
                path="fluid",
                startPlug= "square",
                startPlugSize= 2,
                #endPlug= "behind",
                #endPlugSize= 1,
                startSocket= "right",
                endSocket= "left",
                outline=True,
                endPlugOutline=True,
                #dropShadow= dict(color='#111', dx=0, dy=2, blur=0.2)
              )
        LeaderLine(xml, "Process_1","Process_3", "output_1", "input_9",
                size= 1,
                color= "yellow",
                path= 'magnet',
                startPlug= "square",
                startPlugSize=2,
                #endPlug= "behind",
                #endPlugSize=1,
                startSocket="right",
                endSocket= "left",
                #middleLabel= LeaderLine.pathLabel('influences'),
                #startLabel= LeaderLine.pathLabel('influences'),
                #endLabel= LeaderLine.pathLabel('influences'),
                #startLabel: LeaderLine.captionLabel('START'),
                #middleLabel: LeaderLine.captionLabel('MIDDLE'),
                #endLabel: LeaderLine.captionLabel('END')
                #path= 'arc',
                #dropShadow= dict(color='#111', dx=0, dy=2, blur=0.2)
              )
        LeaderLine(xml,"Process_3", "Process_4","output_9", "input_12",
                size= 8,
                startPlug= "square",
                startPlugSize=2,
                #endPlug= "behind",
                #endPlugSize=1,
                startSocket="right",
                endSocket= "left",
                color= "red",
                path= "grid",
                #dropShadow= dict(color='#111', dx=0, dy=2, blur=0.2)
              )
        Arrow(xml, Position(18*CM,10*CM), Position(23*CM,6*CM), label="MY ARROW", color="steelblue", width=4)
        Circle(xml, Position(18*CM,5*CM), 3*CM, label="CIRCLE", color="yellow", width=4)
        Point(xml, position=Position(19*CM,9*CM), label="point", color="green")
        Point(xml, position=Position(14*CM,2*CM), label="c", color="blue")
        with ForeignObject(xml, 15*CM,7*CM,width=10*CM, height=5*CM):
            xml.div("HELLO",style="background-color: yellow; border-radius: 8px;")

main()
