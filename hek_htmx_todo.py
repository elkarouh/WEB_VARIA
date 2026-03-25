#!/usr/bin/env python3
# -*- coding: iso-8859-1 -*-
""" https://www.bitecode.dev/p/a-little-taste-of-htmx-part-1 """
from bottle import debug, redirect, request, response, route, run
from bottle import Bottle
from hek_htmx import HTMX, HTMX
from py2html import Builder, SELFCLOSING , NOCONTENT, py2html

def Header(xml):
    with xml.head:
        xml.title("Todo List")
        xml.link(SELFCLOSING,rel="stylesheet", href="https://cdn.jsdelivr.net/npm/@picocss/pico@1/css/pico.min.css")
        xml.script(src="https://unpkg.com/htmx.org@1.9.6")
        xml.style("""
            li { list-style-type: none !important; } 
            input:checked + label { text-decoration: line-through; }
            tr.htmx-swapping td {
              opacity: 0;
              transition: opacity 1s ease-out;
            }
            """)
class Task_Create_Widget(HTMX):
    def as_html(self, xml, **kwargs):
        with xml.form(**kwargs):
            xml.input(SELFCLOSING,type="text", name="title", placeholder="New task", value="", autocomplete="off")
            xml.button("Add",type="submit", value="Add", class_="button-primary", role="button")            
    def method(self):
        return ("hx-post","/tasks/")
    def target(self):
        return "body"
    def process_post_request(self):
        #print(f"POST {request.params.keys()=}")
        title = request.forms.get("title")
        if title:
            self.model.add_todo(title)
        redirect("/")    

class ShowPerson(HTMX):
    def as_html(self,xml,**kwargs):
        with xml.div(**kwargs):
            with xml.div:
                xml.label("First Name")
                xml.write(f": {self.model.firstName}")
            with xml.div:
                xml.label("Last Name")
                xml.write(f": {self.model.lastName}")
            with xml.div:
                xml.label("Email")
                xml.write(f": {self.model.email}")            
            xml.button("Click To Edit", class_="btn btn-primary")
    def method(self):
        return ("hx-get","/contact/1/edit")
    def swap(self):
        return "outerHTML"     
    def process_get_request(self):
        with Builder() as xml:
            UpdatePersonForm(xml, routing_engine=self.routing_engine, model=self.model)
        return str(xml)

class CancelButton(HTMX):
    def as_html(self,xml,**kwargs):
        xml.button("Cancel",class_="btn", **kwargs)
    def method(self):
        return ("hx-get","/contact/1/")
    def process_get_request(self):
        with Builder() as xml:
            ShowPerson(xml, routing_engine=self.routing_engine, model=self.model)
        return str(xml)           
class UpdatePersonForm(HTMX):   
    def as_html(self,xml,**kwargs):     
        with xml.form(**kwargs):
            with xml.div:
                xml.label("First Name")
                xml.input(type="text", name="firstName", value=self.model.firstName)
            with xml.div(class_="form-group"):
                xml.label("Last Name")
                xml.input(type="text", name="lastName", value=self.model.lastName)
            with xml.div(class_="form-group"):
                xml.label("Email Address")
                xml.input(type="email", name="email", value=self.model.email)
            xml.button("Submit",class_="btn")
            CancelButton(xml, routing_engine=self.routing_engine, model=self.model)
    def method(self):
        return ("hx-put","/contact/1")        
    def target(self):
        return "this"
    def swap(self):
        return "outerHTML"     
    def process_put_request(self):
        firstName = request.forms.get("firstName")
        lastName = request.forms.get("lastName")
        email = request.forms.get("email")
        #print(f"{firstName=} {lastName=} {email=}")
        # UPDATE THE MODEL !!!!
        self.model.firstName=firstName
        self.model.lastName=lastName
        self.model.email=email
        # UPDATE THE VIEW
        with Builder() as xml:
            ShowPerson(xml, routing_engine=self.routing_engine, model=self.model)
        return str(xml)  

class Task_Delete_Widget(HTMX):
    def __init__(self,xml, text_content, routing_engine, model, task_id, **kwargs):
        self.task_id=task_id
        self.text_content=text_content
        super().__init__(xml, routing_engine=routing_engine, model=model, **kwargs)
    def as_html(self,xml,**kwargs):
        xml.a(self.text_content,**kwargs)
    def method(self):
        return ("hx-delete",f"/tasks/{self.task_id}")
    def swap(self):
        return "outerHTML"
        return "outerHTML swap:1s"
    def target(self):
        return "body"
    def dialog(self):
        return
        return "Are you sure??"        
    def process_delete_request(self):
        print("DELETING", self.task_id)
        self.model.delete_todo()
        redirect("/")

class Tasks_Show_Count_Widget(HTMX):
    def as_html(self,xml,**kwargs):
        counts_done,counts_total = self.model.count_todos()
        with xml.h1(**kwargs):
            xml.write("Todo")
            xml.span(f"({counts_done}/{counts_total})")        
    def trigger(self):
        return "count-changed from:body"
    def method(self):
         return ("hx-get",f"/counts/")
    def swap(self):
        return "outerHTML"
    def process_get_request(self):
        #print("DETECTED AN EVENT")
        #print("COUNT WIDGET\n", self.model)
        with Builder() as xml:
            Tasks_Show_Count_Widget(xml, routing_engine=self.routing_engine, model=self.model)
        return str(xml)
 
class Task_Change_Status_Widget(HTMX):
    def __init__(self,xml, routing_engine, model, task, **kwargs):
        self.task=task
        super().__init__(xml, routing_engine=routing_engine, model=model,**kwargs)
    def as_html(self,xml,**kwargs):
        if self.task.done:
            kwargs['checked']=True
        xml.input(type="checkbox",
                  name="task",
                  id=f"task{self.task.task_id}",
                  value=self.task.task_id,
                  **kwargs)
    def trigger(self):
        return "change"
    def method(self):
        return ("hx-put",f"/tasks/{self.task.task_id}", "ONE PARAMETER")
    def swap(self):
        return "outerHTML"
    def target(self):
        return "closest tr" 
    def process_put_request(self):
        params=list(request.params.keys())
        param=params[0]
        print("PUT METHOD IS BEING CALLED for task", self.task.task_id, "with param", param)
        #print(f"{self.routing_engine.routes=}")
        # UPDATE THE MODEL
        if self.task.done:
            self.model.set_task_status(self.task.task_id, 0)            
        else:
            self.model.set_task_status(self.task.task_id, 1)            

        # create an event to notify subscribers
        #print("SETTING HEADER")        
        response.set_header("HX-Trigger","count-changed")
        # UPDATE THE VIEW
        with Builder() as xml:
            self.task.as_html(xml, self.routing_engine)
        return str(xml)  
##################################################################################################

########################################################
from dataclasses import dataclass, asdict 
@dataclass 
class Task:
    task_id: int
    title: str
    parent : 'TODO_APP'
    done: int = 0
    def set_task_status(self,task_id, value) -> None:
        self.done=value
        todo.set_task_status(self.task_id, value) # PERSIST    
    def delete_todo(self):
        self.parent.delete_todo(self.task_id)
    def as_html(self, xml, routing_engine):
        with xml.tr(class_=True):
            with xml.td:
                Task_Change_Status_Widget(xml, routing_engine=routing_engine, model=self, task=self)
            xml.td(self.task_id)
            xml.td(self.title)
            xml.td(self.done)
            with xml.td:
                Task_Delete_Widget(xml, 'X', routing_engine=routing_engine, model=self, task_id=self.task_id)                

@dataclass 
class Person:
    firstName: str 
    lastName: str 
    email: str 
    def as_html(self,xml, routing_engine):
        ShowPerson(xml, routing_engine=routing_engine, model=self)        

class TODO_APP:
    def __init__(self, routing_engine):
        self.routing_engine=routing_engine
        routing_engine.route("/",  callback=self.index)
        # retrieve model from database
        self.tasks=[Task(task_id=task['id'],title=task['title'], done=task['done'], parent=self) for task in todo.list_todos()]
        self.owner=Person(firstName="Joe",lastName="Doe",email="Joe.Doe@email.com")
    def find(self, task_id) -> int:
        for i,task in enumerate(self.tasks):
            if task.task_id==task_id:
                break
        else:
            return None # not found
        return i
    def add_todo(self,title) -> None:
        todo.add_todo(title) # PERSIST
        for task in todo.list_todos() :
            if task['title']==title:
                new_id=task['id']
        self.tasks.append(Task(task_id=new_id,title=title, parent=self))
    def delete_todo(self,task_id) -> None:
        i=self.find(task_id)
        if i is not None:
            del self.tasks[i]
        else:
            print(f"TASK {task_id} NOT FOUND:  {len(self.tasks)=}")
        todo.delete_todo(task_id) # PERSIST
    def list_todos(self) -> list[Task]:
        return self.tasks
    def count_todos(self) -> int:
        return len([t for t in self.tasks if t.done]),len(self.tasks)
    def __str__(self):
        tasks=todo.list_todos()
        return "\n".join( f"{task['id']} {task['title']} {task['done']}" for task in tasks)

    ############################################# THE VIEW PART ############################   
    def as_html(self,xml):
        xml.write_doctype("html")
        with xml.html:
            Header(xml)
            with xml.body:
                with xml.div(class_="container"):
                    xml.br(SELFCLOSING)
                    Tasks_Show_Count_Widget(xml,routing_engine=self.routing_engine, model=self)
                    Task_Create_Widget(xml, routing_engine=self.routing_engine, model=self)
                    with xml.form(id="checked-contacts"):
                        with xml.table:
                            with xml.thead:
                                with xml.tr:
                                    xml.th()
                                    xml.th("Id")
                                    xml.th("Tile")
                                    xml.th("Status")
                            with xml.tbody(id="tbody"):
                                for task in self.tasks:                    
                                    task.as_html(xml, self.routing_engine)                    
                    if 1:
                        self.owner.as_html(xml, self.routing_engine)
    def index(self):
        with Builder() as xml:
            self.as_html(xml)
        return str(xml)
    def run(self):
        run(app=self.routing_engine, host="localhost", port=8080, reloader=True, debug=True)    
#################################################################################################
import todo # this is the persisted model

###################################
import os, webbrowser
import threading
# Start the server in a new thread
def start_server(path):
    '''Start a simple webserver serving path on port'''
    os.chdir(path)
    todo.start_session()
    routing_engine=Bottle()
    TODO_APP(routing_engine).run()
thread = threading.Thread(name='daemon_server',
                      target=start_server,
                      args=('.',),
                      daemon=False
                      )
# Set daemon to false so it will be killed once the main thread is dead.
thread.start()
####################################
# Open the web browser
webbrowser.open(
    f"http://localhost:8080/", new=2, autoraise=True)
