#!/usr/bin/env python3
# -*- coding: iso-8859-1 -*-
from py2html import Builder, SELFCLOSING
with Builder() as xml:
    with xml.html:
        xml.link(SELFCLOSING,rel="stylesheet", href="my_tailwind.css")
        with xml.body:
          with xml.div(class_="relative flex min-h-screen flex-col justify-center overflow-hidden bg-gray-50 py-6 sm:py-12"):
                with xml.div(class_="relative bg-white px-6 pt-10 pb-8 shadow-xl ring-1 ring-gray-900/5 sm:mx-auto sm:max-w-lg sm:rounded-lg sm:px-10"):
                    with xml.div(class_="mx-auto max-w-md"):
                        xml.img(SELFCLOSING,src="https://tailwindcss.com/img/logo.svg", class_="h-6", alt="Tailwind Play")
                        with xml.div(class_="divide-y divide-gray-300/50"):
                            with xml.div(class_="space-y-6 py-8 text-base leading-7 text-gray-600"):
                                xml.p("An advanced online playground for Tailwind CSS, including support for things like:")
                                with xml.ul(class_="space-y-4"):
                                    with xml.li(class_="flex items-center"):
                                        with xml.svg(**{"class":"h-6 w-6 flex-none fill-sky-100 stroke-sky-500 stroke-2", "stroke-linecap":"round", "stroke-linejoin":"round"}):
                                            xml.circle(SELFCLOSING,cx="12", cy="12", r="11")
                                            xml.path(SELFCLOSING,d="m8 13 2.165 2.165a1 1 0 0 0 1.521-.126L16 9", fill="none")
                                        with xml.p(class_="ml-4"):
                                            xml.write("Customizing your")
                                            xml.code("tailwind.config.js",class_="text-sm font-bold text-gray-900")
                                            xml.write("file")
                                    with xml.li(class_="flex items-center"):
                                        with xml.svg(**{"class":"h-6 w-6 flex-none fill-sky-100 stroke-sky-500 stroke-2", "stroke-linecap":"round", "stroke-linejoin":"round"}):
                                            xml.circle(SELFCLOSING,cx="12", cy="12", r="11")
                                            xml.path(SELFCLOSING,d="m8 13 2.165 2.165a1 1 0 0 0 1.521-.126L16 9", fill="none")
                                        with xml.p(class_="ml-4"):
                                            xml.write("Extracting classes with")
                                            xml.code("@apply",class_="text-sm font-bold text-gray-900")
                                    with xml.li(class_="flex items-center"):
                                        with xml.svg(**{"class":"h-6 w-6 flex-none fill-sky-100 stroke-sky-500 stroke-2", "stroke-linecap":"round", "stroke-linejoin":"round"}):
                                            xml.circle(SELFCLOSING,cx="12", cy="12", r="11")
                                            xml.path(SELFCLOSING,d="m8 13 2.165 2.165a1 1 0 0 0 1.521-.126L16 9", fill="none")
                                        xml.p("Code completion with instant preview",class_="ml-4")
                                xml.p("Perfect for learning how the framework works, prototyping a new idea, or creating a demo to share online.")
                            with xml.div(class_="pt-8 text-base font-semibold leading-7"):
                                xml.p("Want to dig deeper into Tailwind?",class_="text-gray-900")
                                with xml.p:
                                    xml.a("Read the docs &rarr;",href="https://tailwindcss.com/docs", class_="text-sky-500 hover:text-sky-600")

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

