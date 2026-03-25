#!/usr/bin/env python3
# -*- coding: iso-8859-1 -*-
from py2html import Builder, SELFCLOSING, REMOTE, LOCAL, translate2javascript
##########################################################################################################


@translate2javascript
def JAVASCRIPT():
    graph = LGraph()
    canvas = LGraphCanvas("#mycanvas", graph)
    class Node:
        def __init__(self, position, *args):
            self.node = LiteGraph.createNode(*args)        
            self.node.pos=position
            graph.add(self.node)
        def setValue(self, value):
            self.node.setValue(value)
        def connect(self,output_slot: int , to_node: Node, input_slot: int):
            self.node.connect(output_slot, to_node.node, input_slot)
        def getOutputData(self, output_slot):
            return self.node.getOutputData(output_slot)
        
    node_var=Node([100,100],"basic/const")
    node_var.setValue(py_init_val)

    node_const=Node([100,200],"basic/const")
    node_const.setValue(1.2)

    node_add=Node([400,100], "math/operation", "+")
    node_watch=Node([600,100],"basic/watch")

    node_var.connect(0, node_add, 0)
    node_const.connect(0, node_add, 1)
    node_add.connect(0, node_watch, 0)
    graph.start()

    for i, myin in enumerate(range(py_init_val,23,2)):
        node_var.setValue(myin)
        graph.runStep()
        myout = node_add.getOutputData(0)
        print('iteration', i,
            'input value:', myin,
            'output value:', myout);

with Builder() as xml:
    xml.write_doctype("html")
    with xml.html(lang="en"):
        with xml.head:
            xml.meta(SELFCLOSING,charset="UTF-8")
            xml.title("CodePen - litegraph example")
            xml.link(SELFCLOSING,rel="stylesheet", href="https://tamats.com/projects/litegraph/css/litegraph.css")
        with xml.body:
            xml.canvas(id="mycanvas", width="1024", height="720", style="border: 1px solid")
            xml.script(src="https://unpkg.com/litegraph.js@0.7.8/build/litegraph.js")
            xml.script(JAVASCRIPT(8, init_val=9)) # pass params to Javascript                

output_filename=__file__+".html"
with open(output_filename, encoding="iso-8859-1", mode="w") as output_file:
    output_file.write(str(xml))
from http.server import HTTPServer, CGIHTTPRequestHandler
import os, webbrowser, threading
# Start the server in a new thread, so that we can open the browser in the main thread
port = 8000
def start_server(path, port=8000):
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

