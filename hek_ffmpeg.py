#!/usr/bin/env python3.10
# -*- coding: iso-8859-1 -*-
from hek_py2html import Builder, SELFCLOSING, py2html
from pscript import py2js

class InputTextBox:
    def __init__(self,xml, label, ID, placeholder, NEEDSVIDEO=False):
        with xml.div(class_="pure-control-group"+(" needs-video" if NEEDSVIDEO else "")):
            xml.label(label,for_=ID)
            xml.input(SELFCLOSING,id=ID, type="text", placeholder=placeholder)
def InputCheckBox(xml, label, ID):
    with xml.div(class_="pure-control-group"):
        xml.label(label,for_=ID)
        xml.input(SELFCLOSING,id=ID, type="checkbox")
def InputComboBox(xml, label, ID, options, NEEDSVIDEO=False):
    with xml.div(class_="pure-control-group"+(" needs-video" if NEEDSVIDEO else "")):
        xml.label(label,for_=ID)
        with xml.select(id=ID):
            for LABEL,VALUE,DEFAULT in options:
                if DEFAULT:
                    xml.option(LABEL,value=VALUE, selected="selected")
                else:
                    xml.option(LABEL,value=VALUE)
def Link(xml, text, **kwargs):
    xml.a(text, style="color: blue;text-decoration: none;",**kwargs)
def H1(xml,text=None,**kwargs):
    if text is None: # i am a parent
        return xml.h1(style="text-align: center;font-weight: 100;",**kwargs)
    else: 
        xml.h1(text,style="text-align: center;font-weight: 100;",**kwargs)
def H2(xml,text=None,**kwargs):
    if text is None: # # i am a parent
        return xml.h2(style="text-align: center;font-weight: 100;font-size: 16pt;",**kwargs)
    else:
        xml.h2(text, style="text-align: center;font-weight: 100;font-size: 16pt;",**kwargs)
def Footer(xml,**kwargs): # THIS IS A PARENT ELEMENT SO IT MUST RETURN !!!
    return xml.footer(style="text-align: center; font-weight: 100;")
def Pre(xml,text,**kwargs):
    xml.pre(text, style="border-radius: 10px; overflow: hidden; box-shadow: 0 0 10px rgba(0, 0, 0, 0.1); background-color: aquamarine; padding: 1em; margin: 0; font-family: Inconsolata, Monaco, Consolas, monospace; white-space: pre-wrap; word-wrap: break-word; word-break: break-word;",**kwargs)

def Body(xml):
    return xml.body(style='margin: 0 auto; padding-bottom: 1em; width: 95%; max-width: 768px; font-family: "Open Sans", "Segoe UI", Avenir, Ubuntu, Tahoma, Verdana, Helvetica, sans-serif; font-size: 16pt;') 
def Header(xml):
    with xml.head:
        xml.meta(SELFCLOSING,**{"http-equiv":"content-type", "content":"text/html; charset=UTF-8"})
        xml.meta(SELFCLOSING,charset="utf-8")
        xml.title("ffmpeg buddy")
        xml.base(SELFCLOSING,href=".")
        xml.meta(SELFCLOSING,name="viewport", content="initial-scale=1.0, user-scalable=no")
        xml.link(SELFCLOSING,rel="icon", href="data:;base64,iVBORw0KGgo=") # avoid favicon.ico error
        #xml.link(SELFCLOSING,rel="stylesheet",href="https://unpkg.com/purecss@2.1.0/build/pure-min.css",integrity="sha384-yHIFVG6ClnONEA5yB5DJXfW2/KC173DIQrYoZMEtBvGzmf0PKiGyNEqe9N6BNDBH",crossorigin="anonymous")
        xml.link(SELFCLOSING,rel="stylesheet",href="https://cdn.jsdelivr.net/npm/purecss@3.0.0/build/pure-min.css", integrity="sha384-X38yfunGUhNzHpBaEBsWLO+A0HDYOQi8ufWDkZ0k9e0eXz/tH3II7uKZ9msv++Ls",crossorigin="anonymous")
        @py2js
        def JAVASCRIPT():
            def quoteFilename(filename):
                return filename
            def percent(n):
                return float(n)/100
            def getScaleFlag(w, h):
                w=w.strip() or "-1"; h=h.strip() or "-1"
                if w in ("100%","-1") and h in ("100%","-1"):
                    return None
                if w.endsWith("%"):
                    w = f"iw*{percent(w[:-1])}" 
                if h.endsWith("%"):
                    h = f"ih*{percent(h[:-1])}"
                return f"-vf 'scale={w}:{h}'"
            def render():
                inputFilename = inputFilenameEl.value.strip() or "input.mp4"
                outputFilename = outputFilenameEl.value.strip() or "output.gif"
                hasVideo = not disableVideoEl.checked
                hasAudio = not disableAudioEl.checked
                videoFlags = []
                if hasVideo:
                    scaleFlag = getScaleFlag(scaleWidthEl.value, scaleHeightEl.value)
                    framerate = parseInt(framerateEl.value.strip(), 10) or None
                    rotation = rotateEl.value
                    if scaleFlag:
                        videoFlags.append(scaleFlag)
                    if framerate:
                        videoFlags.append(f'-r {framerate}')
                    if rotation != "no rotation":
                        videoFlags.append(rotation)
                else:
                    videoFlags.append("-vn")
                startAt = startAtEl.value.strip()
                endAt = endAtEl.value.strip()
                outputEl.innerText = " ".join(["ffmpeg","-i",quoteFilename(inputFilename)])
                if videoFlags:
                    outputEl.innerText += " " + " ".join(videoFlags)
                if not hasAudio or startAt or endAt:
                    outputEl.innerText += " "+" ".join(["" if hasAudio else "-an",
                                                      f"-ss '{startAt}'" if startAt else "",
                                                      f"-to '{endAt}'" if endAt else "",
                                                      quoteFilename(outputFilename)])
                else:
                    outputEl.innerText += " " +quoteFilename(outputFilename)
                for el in document.getElementsByClassName("needs-video").values():
                    if hasVideo:
                        el.removeAttribute("hidden")
                    else:
                        el.setAttribute("hidden", "hidden")
            def main():               
                def cb(event):
                    event.preventDefault()
                    render()
                formEl.addEventListener("input", render)
                formEl.addEventListener("change", render)
                formEl.addEventListener("submit", cb);
                render()
            main()
        xml.script(JAVASCRIPT)
        xml.script('window.addEventListener("load", JAVASCRIPT)')            

@py2html
def main(xml=""):
    xml.write_doctype("html")
    with xml.html:
        Header(xml)
        with Body(xml):
            H1(xml,"ffmpeg buddy")
            with H2(xml):
                xml.write("a friend to help you build")
                Link(xml,"ffmpeg",href="https://ffmpeg.org/")
                xml.write("commands")
            Pre(xml,"ffmpeg -i input_file output.gif", id="outputEl")
            with xml.form(id="formEl", class_="pure-form pure-form-aligned"):
                with xml.fieldset:
                    # TIP: suffix all ids of elements with El !!!
                    InputTextBox(xml,"Input filename","inputFilenameEl","input.mp4")
                    InputTextBox(xml,"Output filename","outputFilenameEl","output.gif")
                    InputCheckBox(xml,"Disable video?","disableVideoEl")
                    InputCheckBox(xml,"Disable audio?","disableAudioEl")
                    InputTextBox(xml,"Scale width (enter a number, a number, a % or -1 to maintain aspect ratio)","scaleWidthEl","100%", NEEDSVIDEO=True)
                    InputTextBox(xml,"Scale height (enter a number, a number, a % or -1 to maintain aspect ratio)","scaleHeightEl","100%", NEEDSVIDEO=True)
                    InputTextBox(xml,"Framerate","framerateEl","24",NEEDSVIDEO=True)
                    InputComboBox(xml,"Rotate","rotateEl",[
                                ("none","no rotation",True),
                                ("90º clockwise","-vf 'transpose=1'",False),
                                ("90º counter-,se","-vf 'transpose=2'",False),
                                ("180º","-vf 'transpose=2,transpose=2'",False)    
                                ], NEEDSVIDEO=True)                        
                    InputTextBox(xml,"Start time (HH:MM:SS)","startAtEl","00:00:00")                            
                    InputTextBox(xml,"End time (HH:MM:SS)","endAtEl","00:00:00")    
            with Footer(xml):
                xml.write("Made by")
                Link(xml,"Evan Hahn",class_="evanhahn-link", href="https://evanhahn.com/")

output_filename=__file__+".html"
with open(output_filename, encoding="iso-8859-1", mode="w") as output_file:
    output_file.write(main())
from http.server import HTTPServer, CGIHTTPRequestHandler
import os, webbrowser, threading
# Start the server in a new thread, so that we can open the browser in the main thread
port = 8001
def start_server(path, port=8001):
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
