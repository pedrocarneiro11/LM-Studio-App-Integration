from reactpy import component, html, run

import asyncio
import os

from Python.chat import chat
from reactpy import component, html, run
from reactpy.backend.flask import configure

from flask import Flask, render_template

chat_instance = chat()

template_dir = './templates'

app = Flask(__name__, template_folder=template_dir)

@app.route('/')
def home():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)