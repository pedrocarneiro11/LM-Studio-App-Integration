# import PySimpleGUI as sg
import main
import asyncio
import os

from chat import chat
from reactpy import component, html, run
from reactpy.backend.flask import configure

from flask import Flask
from fasthtml.common import *

#TODO: REFAZER O FRONT END(QUE ANTERIORMENTE FOI FEITO NO PYSIMPLEGUI) NO FASTHTML

chat_instance = chat()

# Port: localhost:5001

app, rt = fast_app(live=True)

@rt('/')
def get():
    page = Html(
        Head(Title('Chat com LLM')),
        Body(
            Div(
            P('Digite seu prompt'),
            Input(placeholder="Digite seu prompt aqui... ", id="prompt-input"),
            Button("Enviar Prompt"),
            
            hx_get="/change"
            )
        )        
    )

    return page


serve()






















































# ---------------- ------------------- ------------------------------ -------------------

# reactpy interface

#     @component
#     def App():
#         return html.div(
#             html.h1("Hello, world!"),
#             html.h2("Digite seu prompt: "),
#             html.input(placeholder="Digite seu prompt aqui... ", id="prompt-input"),
#         )
#     
#     
#     app = Flask(__name__)
#     configure(app, App)
#     
#     # Run the reactpy app with Flask
#     run(App)


# ---------------- ------------------- ------------------------------ -------------------


#            PySimpleGUI Interface
# def chat_UI():
#     layout = [
#         [sg.Text("Digite seu prompt"), sg.InputText(key='-INPUT')], [sg.Button("Enviar Prompt")]
#         ]
#     
#     window = sg.Window("Enter", layout, margins=(100, 50)) # OK
# 
#     while True:
#         event, values = window.read()
#         # End program if user closes window or
#         # presses the OK button
#         if event == sg.WIN_CLOSED:
#             break
#         if event == "Enviar Prompt":
#             chat_instance = chat()
#             asyncio.run(chat_instance.execute_chat())
# 
#     window.close()
# 
# chat_UI()