#!/usr/bin/env python3
# -*- coding: iso-8859-1 -*-
from py2html import Builder, SELFCLOSING, Element
from hek_htmx import HTMX, LOCAL


def header(xml):
    with xml.head:
        xml.title("Flask HTMX ALPINE App")
        xml.link(
            SELFCLOSING,
            href="https://cdn.jsdelivr.net/npm/bootstrap@5.0.0-beta1/dist/css/bootstrap.min.css",
            rel="stylesheet",
            integrity="sha384-giJF6kkoqNQ00vy+HMDP7azOuL0xtbfIcaT9wjKHr8RbDVddVHyTfAAsrekwKmP1",
            crossorigin="anonymous",
        )
        xml.script(src="https://unpkg.com/htmx.org@1.5.0")
        xml.style("tr.htmx-swapping td {opacity: 0;transition: opacity 0.5s ease-out;}")


############################################# STYLES ##############################################
class BodyStyle(Element):
    def style(self):
        return "padding: 20px;"


class TableStyle(Element):
    def style(self):
        return "font-family: arial, sans-serif; border-collapse: collapse; width: 100%;"


class TD_Style(Element):
    def style(self):
        return "border: 1px solid #383737; text-align: left; padding: 8px;"


class TH_Style(Element):
    def style(self):
        return "border: 1px solid #383737; text-align: left; padding: 8px;"


class TR_Style(Element):
    def __init__(self, row_number):
        self.row_number = row_number

    def style(self):
        if (self.row_number % 2) == 0:
            return "background-color: #dddddd;"
        return ""


########################################################################################################
class MyBody(HTMX, BodyStyle):
    def __init__(self, xml, **kwargs):
        kwargs["tag"] = "body"
        HTMX.__init__(self, xml, **kwargs)


class MyTable(HTMX, TableStyle):
    def __init__(self, xml, **kwargs):
        kwargs["tag"] = "table"
        HTMX.__init__(self, xml, **kwargs)


class MyTH(HTMX, TH_Style):
    def __init__(self, xml, *args, **kwargs):
        kwargs["tag"] = "th"
        HTMX.__init__(self, xml, *args, **kwargs)


class MyTD(HTMX, TD_Style):
    def __init__(self, xml, *args, **kwargs):
        kwargs["tag"] = "td"
        HTMX.__init__(self, xml, *args, **kwargs)


class MyTR(HTMX, TR_Style):
    def __init__(self, xml, row_number, *args, **kwargs):
        kwargs["tag"] = "tr"
        TR_Style.__init__(self, row_number)
        HTMX.__init__(self, xml, *args, **kwargs)


##########################################################################
class MyFORM(HTMX):
    def __init__(self, xml, *args, **kwargs):
        kwargs["tag"] = "form"
        kwargs["class_"] = "btn btn-primary"
        HTMX.__init__(self, xml, *args, **kwargs)

    def method(self):
        return ("hx-post", "/submit")

    def target(self):
        return "#new-book"

    def swap(self):
        return "beforeend"


class EditButton(HTMX):
    def __init__(self, xml, book_id, *args, **kwargs):
        self.book_id = book_id
        kwargs["class_"] = "btn btn-primary"
        HTMX.__init__(self, xml, "Edit Title", **kwargs)

    def method(self):
        return ("hx-get", f"/get-edit-form/{self.book_id}")


class DeleteButton(HTMX):
    def __init__(self, xml, book_id, *args, **kwargs):
        self.book_id = book_id
        kwargs["class_"] = "btn btn-primary"
        HTMX.__init__(self, xml, "Delete", *args, **kwargs)

    def method(self):
        return ("hx-delete", f"/delete/{self.book_id}")


#####################################################################################################################################
def table_body(xml, books):
    with xml.tbody(
        **{
            "id": "new-book",
            "hx-target": "closest tr",
            "hx-swap": "outerHTML swap:0.5s",
        }
    ):
        for i, book in enumerate(books):
            with MyTR(xml, i):
                MyTD(xml, f"{book.title}")
                MyTD(xml, f"{book.name}")
                # xml.td(f"{book.Author.name}")
                with MyTD(xml):
                    EditButton(xml, book.book_id)
                with MyTD(xml):
                    DeleteButton(xml, book.book_id)


def body(xml, books):
    with MyBody(xml):
        xml.h1("Book Recommendations")
        with MyFORM(xml, class_="mb-3"):
            xml.input(
                SELFCLOSING,
                type="text",
                placeholder="Book Title",
                name="title",
                class_="form-control mb-3",
            )
            xml.input(
                SELFCLOSING,
                type="text",
                placeholder="Book Author",
                name="author",
                class_="form-control mb-3",
            )
            xml.button("Submit", type="submit", class_="btn btn-primary")
        with MyTable(xml):
            with xml.thead:
                with xml.tr:
                    MyTH(xml, "Book Title", scope="col")
                    MyTH(xml, "Book Author", scope="col")
            table_body(xml, books)


class Book:
    def __init__(self, title):
        self.title = title
        self.book_id = 777
        self.name = title + "_name"


books = [Book("book1"), Book("book2"), Book("book3")]
# with Builder() as xml:
#    xml.write_doctype("html")
#    with xml.html(lang="en"):
#        header(xml)
#        body(xml, books)
with Builder() as xml:
    xml.write_doctype("html")

    with xml.html(lang="en"):
        header(xml)
        body(xml, books)

output_filename = __file__ + ".html"
with open(output_filename, encoding="utf8", mode="w") as output_file:
    output_file.write(str(xml))

################################################
from flask import Flask, send_file
from flask_htmx import HTMX

app = Flask(__name__)
htmx = HTMX(app)


@app.route("/")
def index():
    return send_file(output_filename)


###################################
import os, webbrowser
import threading

# Start the server in a new thread
port = 5000


def start_server(path, port=5000):
    """Start a simple webserver serving path on port"""
    os.chdir(path)
    app.run()


thread = threading.Thread(
    name="daemon_server", target=start_server, args=(".", port), daemon=False
)
# Set daemon to false so it will be killed once the main thread is dead.
thread.start()
####################################
# Open the web browser
webbrowser.open(f"http://localhost:{port}/", new=2, autoraise=True)
