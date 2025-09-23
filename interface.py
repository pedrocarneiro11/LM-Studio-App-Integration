# import PySimpleGUI as sg
import main
import asyncio

from chat import chat

from reactpy import component, html, run
from reactpy.backend.flask import configure

from flask import Flask


@component
def App():
    return html.h1("Hello, world!")


app = Flask(__name__)
configure(app, App)

# Run the reactpy app with Flask
run(App)




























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