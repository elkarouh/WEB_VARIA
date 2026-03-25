#!/usr/bin/env python3
# -*- coding: iso-8859-1 -*-
"""https://concrete.style/"""
from py2html import Builder, SELFCLOSING
USE_CLASSLESS=True 
with Builder() as xml:
    xml.write_doctype("html")
    with xml.html(class_="no-js", lang="en"):
        with xml.head:
            xml.meta(SELFCLOSING,**{"http-equiv":"content-type", "content":"text/html; charset=UTF-8"})
            xml.meta(SELFCLOSING,charset="utf-8")
            xml.meta(SELFCLOSING,**{"http-equiv":"x-ua-compatible", "content":"ie=edge"})
            xml.title("Louis Merlin")
            xml.meta(SELFCLOSING,name="description", content="Louis Merlin")
            xml.meta(SELFCLOSING,name="viewport", content="width=device-width, initial-scale=1, shrink-to-fit=no")
            xml.link(SELFCLOSING,async_=True, rel="stylesheet", href="CSS/normalize.css")
            if USE_CLASSLESS:
                #xml.link(SELFCLOSING,async_=True, rel="stylesheet", href="https://cdn.jsdelivr.net/npm/water.css@2/out/water.css") # https://watercss.kognise.dev
                #xml.link(SELFCLOSING,async_=True, rel="stylesheet", href="https://cdn.simplecss.org/simple.min.css")
                #xml.link(SELFCLOSING,async_=True, rel="stylesheet", href="https://cdn.jsdelivr.net/npm/@picocss/pico@1/css/pico.min.css")
                xml.link(SELFCLOSING,async_=True, rel="stylesheet", href="https://classless.de/classless.css") # HEK: add white-space: normal !important;
            else:
                xml.link(SELFCLOSING,async_=True, rel="stylesheet", href="CSS/concrete.css")
            xml.style("""html {
          font-size: 100%;
        }

        body {
          background-color: #ffffff;
          color: #000000;

          /*
          background-color: #bd4f6c;
          background-image: linear-gradient(326deg, #bd4f6c 0%, #d7816a 74%);
          background-color: #eec0c6;
          background-image: linear-gradient(315deg, #eec0c6 0%, #7ee8fa 74%);
          background-color: #90d5ec;
          background-image: linear-gradient(315deg, #90d5ec 0%, #fc575e 74%);
          background-color: #d8dede;
          background-image: linear-gradient(315deg, #d8dede 0%, #e5bdf6 74%);
          background-color: #6a93cb;
          background-image: linear-gradient(315deg, #6a93cb 0%, #a4bfef 74%);
          */
        }

        img {
          border-radius: 1.4cm 0 0 0;
        }

        .column {
          padding: 0.5cm;
          border-radius: 1.4cm;
        }

        #left-column {
          flex: 7cm;
          flex-shrink: 0;
          border-radius: 1.4cm 0 0 1.4cm;
          background-color: #cccccc;
        }

        .container, #left-column {
          box-shadow:  20px 20px 60px #cccccc,
                      -20px -20px 60px #ffffff;
        }

        ul {
          padding-left: 0.5cm;
        }

        li {
          margin-bottom: 0;
        }

        td {
          border: none;
          padding: 0.14cm 0;
          min-width: 1.6cm;
          white-space: normal !important;
        }          
        }
        @media (prefers-color-scheme: dark) {
          body {
            color: #ffffff;
            background-color: #000000;
          }
          .container {
            background-color: #000000;
          }
          #left-column {
            background-color: #333333;
          }
          .container, #left-column {
            box-shadow:  20px 20px 60px #333333,
                        -20px -20px 60px #000000;
          }
        }

        @media print {
          .container {
            box-shadow: none;
            margin: 0;
            border-radius: 0;
          }
          #left-column {
            border-radius: 0;
            box-shadow: none;
          }
          img {
            border-radius: 0;
          }
        }

        h1 {
          font-size: 1cm;
          margin-bottom: 0cm;
          margin-top: 0.2cm;
        }
        h2 {
          font-size: 0.6cm;
        }
        h2, h4, h5 {
          margin: 0.3cm 0;
        }

        table {
          margin-bottom: 0.6cm;
        }

        .title {
          font-weight: 800;
          text-align: center;
          margin-bottom: 0cm;
        }
        .subtitle {
          text-align: center;
          margin-top: 0cm;
        }

        .links {
          text-align: center;
          font-size: 0.4cm;
        }

        .is-orange {
          box-shadow: inset 0 -0.1cm 0 #ff6600;
        }
        .is-blue {
          box-shadow: inset 0 -0.1cm 0 #0000ff;
        }
        .is-yellow {
          box-shadow: inset 0 -0.1cm 0 #ffff00;
        }
        .is-green {
          box-shadow: inset 0 -0.1cm 0 #009900;
        }
        .is-red {
          box-shadow: inset 0 -0.1cm 0 #ff0000;
        }

        @media only screen and (max-width: 21cm) {
          .container {
            flex-direction: column-reverse;
            width: unset;
            height: unset;
            margin: 0;
          }
          .column {
            width: 100%;
          }
          .container, #left-column {
            box-shadow: none;
            border-radius: 0;
          }
          img {
            border-radius: 0;
            display: block;
            margin: auto auto;
          }
        }""")
        with xml.body:
            with xml.div(class_="container",style="""width: 25cm; height: 35cm;
          margin: 1cm auto; 
          font-size: 0.4cm;
          display: flex;
          flex-direction: row wrap;
          padding: 0;
          border-radius: 1.4cm;
          background-color: #ffffff;"""):
                with xml.div(class_="column", id="left-column"):
                    xml.img(SELFCLOSING,src="CSS/12018334.png")
                    xml.br(SELFCLOSING)
                    xml.br(SELFCLOSING)
                    with xml.div(class_="links"):
                        with xml.div:
                            xml.a("louismerl.in",target="_blank", rel="noopener noreferrer", href="https://louismerl.in/")
                        with xml.div:
                            xml.a("github.com/louismerlin",target="_blank", rel="noopener noreferrer", href="https://github.com/louismerlin")
                        with xml.div:
                            xml.a("linkedin.com/in/louis-merlin",target="_blank", rel="noopener noreferrer", href="https://linkedin.com/in/louis-merlin/")
                        with xml.div:
                            xml.a("hello@louismerl.in",href="mailto:hello@louismerl.in")
                        with xml.div:
                            xml.a("@merlin@infosec.exchange",rel="me", href="https://infosec.exchange/@merlin")
                    xml.br(SELFCLOSING)
                    with xml.h2:
                        xml.write("What I")
                        xml.span("can do",class_="is-green")
                    with xml.ul:
                        xml.li("Fluent in English and French")
                        xml.br(SELFCLOSING)
                        xml.li("Rust")
                        xml.li("Javascript (React, Node)")
                        xml.li("Go")
                        xml.li("Reverse Engineering")
                        xml.li("Python (Django, NumPy)")
                        xml.li("C / C++")
                        xml.li("Docker")
                        xml.li("Blockchain (Ethereum)")
                        xml.li("SQL&NoSQL")
                        xml.li("Style with CSS")
                        xml.li("Scala")
                    with xml.h2:
                        xml.write("What I")
                        xml.span("love",class_="is-red")
                    with xml.ul:
                        xml.li("Reading")
                        with xml.li:
                            xml.write("Playing music (find")
                            xml.strong("Louis Merlin")
                            xml.write("on your favorite streaming platform)")
                        xml.li("Coding stuff")
                        xml.li("Running")
                        xml.li("Making friends")
                with xml.div(class_="column"):
                    with xml.div(class_="title"):
                        xml.h1("Louis Merlin")
                        xml.h4("engineer in cyber security",class_="subtitle")
                        xml.hr(SELFCLOSING)
                    xml.br(SELFCLOSING)
                    with xml.h2:
                        xml.write("Where I")
                        xml.span("worked",class_="is-orange")
                    with xml.table:
                        with xml.tbody:
                            with xml.tr:
                                with xml.td:
                                    xml.write("2021")
                                    xml.br(SELFCLOSING)
                                with xml.td:
                                    xml.a("SRLabs",target="_blank", rel="noopener noreferrer", href="https://www.srlabs.de/")
                                    xml.write("as a security engineer")
                            with xml.tr:
                                xml.td("2021")
                                with xml.td:
                                    xml.a("armasuisse",target="_blank", rel="noopener noreferrer", href="https://www.ar.admin.ch/en/home.html")
                                    xml.write("as a")
                                    xml.a("CYD",target="_blank", rel="noopener noreferrer", href="https://www.ar.admin.ch/en/armasuisse-wissenschaft-und-technologie-w-t/cyber-defence_campus.html")
                                    xml.write("fellow for my")
                                    with xml.b:
                                        xml.a("master thesis",target="_blank", rel="noopener noreferrer", href="https://github.com/louismerlin/master-thesis/releases/download/submitted/thesis.pdf")
                                    xml.write("with")
                                    xml.a("HexHive",target="_blank", rel="noopener noreferrer", href="http://hexhive.epfl.ch/")
                                    xml.write("in software security (6 months)")
                            with xml.tr:
                                xml.td("2020")
                                with xml.td:
                                    xml.a("CYSEC",target="_blank", rel="noopener noreferrer", href="https://cysec.systems/")
                                    xml.write("as an")
                                    xml.b("intern")
                                    xml.write(", working on cybersecurity and software development (2 months)")
                            with xml.tr:
                                with xml.td:
                                    xml.write("2018")
                                    xml.br(SELFCLOSING)
                                with xml.td:
                                    xml.a("JE EPFL",target="_blank", rel="noopener noreferrer", href="https://je.epfl.ch/")
                                    xml.write("as a")
                                    xml.b("freelancer")
                                    xml.write("for a full stack web project (2 months) and a blockchain project (2 months)")
                            with xml.tr:
                                with xml.td:
                                    xml.write("2017")
                                    xml.br(SELFCLOSING)
                                with xml.td:
                                    xml.b("CTO")
                                    xml.write("and")
                                    xml.b("co-founder")
                                    xml.write("of a B2B software company (2 years)")
                            with xml.tr:
                                xml.td("2017")
                                with xml.td:
                                    xml.a("Leflair",target="_blank", rel="noopener noreferrer", href="https://leflair.com/")
                                    xml.write("in Vietnam as an")
                                    xml.b("intern")
                                    xml.write(", working on improving their ERP (2 months)")
                            with xml.tr:
                                with xml.td:
                                    xml.write("2015")
                                    xml.br(SELFCLOSING)
                                with xml.td:
                                    xml.a("AGEPoly",target="_blank", rel="noopener noreferrer", href="https://agepoly.ch/")
                                    xml.write("as IT manager (2 years)")
                    with xml.h2:
                        xml.write("What I")
                        xml.span("accomplished",class_="is-blue")
                    with xml.table:
                        with xml.tbody:
                            with xml.tr:
                                xml.td("2021")
                                with xml.td:
                                    with xml.b:
                                        xml.write("Master of Science MSc in Computer Science - Cyber Security at")
                                        xml.a("EPFL",target="_blank", rel="noopener noreferrer", href="https://epfl.ch/")
                                        xml.write("and")
                                        xml.a("ETHZ",target="_blank", rel="noopener noreferrer", href="https://ethz.ch/")
                            with xml.tr:
                                with xml.td:
                                    xml.write("spring")
                                    xml.br(SELFCLOSING)
                                with xml.td:
                                    with xml.b:
                                        xml.a("CYD Fellowship",target="_blank", rel="noopener noreferrer", href="https://twitter.com/EPFL_ReO/status/1356256471609126915")
                                    xml.write("for my master thesis at")
                                    xml.a("HexHive",target="_blank", rel="noopener norefferer", href="https://hexhive.epfl.ch/")
                            with xml.tr:
                                with xml.td:
                                    xml.write("2014")
                                    xml.br(SELFCLOSING)
                                with xml.td:
                                    xml.b("Student representative")
                                    xml.write("for 5 years during my studies at")
                                    xml.b("EPFL")
                            with xml.tr:
                                xml.td("2019")
                                with xml.td:
                                    with xml.b:
                                        xml.write("Bachelor's degree at")
                                        xml.a("EPFL",target="_blank", rel="noopener noreferrer", href="https://epfl.ch/")
                                    xml.write("in Computer Science (Lausanne, Switzerland)")
                            with xml.tr:
                                with xml.td:
                                    xml.write("since")
                                    xml.br(SELFCLOSING)
                                with xml.td:
                                    xml.write("Great performances at")
                                    xml.b("CTFs worldwide")
                                    xml.write("with the")
                                    xml.a("polygl0ts",target="_blank", rel="noopener noreferrer", href="https://ctftime.org/team/53791")
                                    xml.write("and the")
                                    xml.a("0rganizers",target="_blank", rel="noopener noreferrer", href="https://ctftime.org/team/42934")
                                    xml.write("(top 10 in 2021,")
                                    xml.a("10th place",target="_blank", rel="noopener noreferrer", href="https://actu.epfl.ch/news/we-managed-to-score-an-amazing-10th-place-at-defco/")
                                    xml.write("at")
                                    xml.b("DEFCON 29")
                                    xml.write(")")
                            with xml.tr:
                                with xml.td:
                                    xml.write("summer")
                                    xml.br(SELFCLOSING)
                                with xml.td:
                                    xml.a("Xgrant Entrepreneurship Camps",target="_blank", rel="noopener noreferrer", href="https://www.swissnexsanfrancisco.org/startups/xgrant/")
                                    xml.write("in San Francisco")
                            with xml.tr:
                                with xml.td:
                                    xml.write("spring")
                                    xml.br(SELFCLOSING)
                                with xml.td:
                                    xml.a("Innosuisse Start-up Training: Business Concept",target="_blank", rel="noopener noreferrer", href="https://louismerl.in/BusinessConcept.pdf")
                                    xml.write(", a 14-week training program")
                            with xml.tr:
                                with xml.td:
                                    xml.write("spring")
                                    xml.br(SELFCLOSING)
                                with xml.td:
                                    xml.a("First place at the Start Hack Hackathon",target="_blank", rel="noopener noreferrer", href="https://twitter.com/START_Hack/status/967761563150057478")
                                    xml.write("where we also won the NEO blockchain prize")
                    with xml.h2:
                        xml.write("What I also")
                        xml.span("coded",class_="is-yellow")
                    with xml.ul:
                        with xml.li:
                            xml.a("ziggy",target="_blank", rel="noopener noreferrer", href="https://github.com/srlabs/ziggy")
                            xml.write("a multi-fuzzer management utility for all of your Rust fuzzing needs")
                        with xml.li:
                            xml.a("dis-cover",target="_blank", rel="noopener noreferrer", href="https://github.com/hexhive/dis-cover")
                            xml.write("my master thesis' project")
                        with xml.li:
                            xml.a("concrete.css",target="_blank", rel="noopener noreferrer", href="https://github.com/louismerlin/concrete.css")
                            xml.write("a simple and to the point CSS microframework, powering this site")
                        with xml.li:
                            xml.a("repfl",target="_blank", rel="noopener noreferrer", href="https://github.com/louismerlin/repfl")
                            xml.write("a web app to find a free room at EPFL")

if 1:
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
else:
    from nicegui import ui
    app = ui.html() #.classes('self-center')
    app.set_content(str(xml))
    ui.run()
