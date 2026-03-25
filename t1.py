#!/usr/bin/env python3
# -*- coding: iso-8859-1 -*-
""" https://www.bitecode.dev/p/a-little-taste-of-htmx-part-1 """
from bottle import debug, redirect, request, route, run
from bottle import Bottle
from hek_htmx import HTMX
from py2html import Builder, SELFCLOSING , NOCONTENT, py2html

def Header(xml):
    with xml.head:
        xml.title("Todo List")
        xml.link(SELFCLOSING,rel="stylesheet", href="https://cdn.jsdelivr.net/npm/@picocss/pico@1/css/pico.min.css")
        xml.script(src="https://unpkg.com/htmx.org@1.9.6")
        xml.style("""li { list-style-type: none !important; } input:checked + label { text-decoration: line-through; }""")

class MyForm(HTMX):
    def __init__(self,xml, routing_engine,**kwargs):
        kwargs['tag']="form"
        #kwargs['class_']="btn btn-primary"
        super().__init__(xml, routing_engine=routing_engine, **kwargs) # a parent has no text content
    def method(self):
        return ("hx-post","/tasks/")
    def target(self):
        return "body"
    def process_request(self):
        #print(f"POST {request.params.keys()=}")
        title = request.forms.get("title")
        if title:
            todo.add_todo(title)
        redirect("/")    

class MyDeleteWidget(HTMX):
    def __init__(self,xml, text_content,routing_engine, task_id, **kwargs):
        self.task_id=task_id
        kwargs['tag']="a"
        #kwargs['class_']="btn btn-primary"
        super().__init__(xml,text_content=text_content, routing_engine=routing_engine,**kwargs)
    def method(self):
        return ("hx-delete",f"/tasks/{self.task_id}")
    def swap(self):
        return "outerHTML"
    def target(self):
        return "body"
    def process_request(self):
        print("DELETING")
        todo.delete_todo(self.task_id)
        redirect("/")

class MyCheckboxWidget(HTMX):
    def __init__(self,xml, routing_engine, task, **kwargs):
        self.task_id=task['id']
        kwargs['tag']="input"
        #kwargs['class_']="btn btn-primary"
        kwargs['type']="checkbox"
        kwargs['name']="task"
        kwargs['id']=f"task{task['id']}"
        kwargs['value']=task['id']
        if task['done']:
            kwargs['checked']=True
        super().__init__(xml, routing_engine=routing_engine, **kwargs)
    def trigger(self):
        return "change"
    def method(self):
        return ("hx-put",f"/tasks/", self.task_id, "HELLO") # 2 parameters
    def swap(self):
        return "outerHTML"
    def target(self):
        return "body"
    def process_request(self):
        params=list(request.params.keys())
        task_id=int(params[0])
        #print("PUT METHOD IS BEING CALLED for task", task_id)
        tasks = todo.list_todos() 
        for task in tasks:
            if task['id']==task_id:
                if task['done']:
                    todo.set_task_status(task_id, 0)
                else:
                    todo.set_task_status(task_id, 1)
                break
        redirect("/")

class MyTaskWidget: 
    def __init__(self,xml, task):
        xml.label(f"{task['title']}",for_=f"task{task['id']}")

@py2html
def Page(xml,routing_engine,model): # don't include the first parameter when calling
    tasks = model.list_todos()
    counts = model.count_todos()
    xml.write_doctype("html")
    with xml.html:
        Header(xml)
        with xml.body:
            with xml.div(class_="container"):
                xml.br(SELFCLOSING)
                with xml.h1:
                    xml.write("Todo")
                    xml.span(f"({counts['done']}/{counts['total']})")
                with MyForm(xml, routing_engine):
                    xml.input(SELFCLOSING,type="text", name="title", placeholder="New task", value="", autocomplete="off")
                    xml.button("Add",type="submit", value="Add", class_="button-primary", role="button")
                with xml.ul:
                    for task in tasks:
                        print(f"{task['id']=} {task['title']=} {task['done']=}")
                        with xml.li:
                            MyCheckboxWidget(xml, routing_engine, task)
                            MyTaskWidget(xml, task)
                            MyDeleteWidget(xml, 'X', routing_engine,task['id'])
##################################################################################################

########################################################
class TASK:
    def render_html(self,xml):
        pass
        
class TODO_APP:
    def __init__(self):
        pass
    def find(cls,task_id) -> 'TASK':
        pass
    def create(cls,title):
        pass
    def read(self, task_id):
        pass
    def delete(self,task_id):
        pass
    def render_html(self,xml):
        self.render_create(xml)
        for task in self.tasks:
            self.render_task(xml)
#################################################################################################
import todo # this is the model
routing_engine=Bottle()
@routing_engine.route("/")
def index():
    return Page(routing_engine, model=todo)  # this is the view       
if __name__ == "__main__":
    run(app=routing_engine, host="localhost", port=8080, reloader=True, debug=True)
