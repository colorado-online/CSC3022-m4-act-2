"""
Filename: main.py
Title: M4_Act_2
Description: Demonstrating Cross-Site Scripting (XSS)
Author: Colorado Online
Student Name: [Enter your full name here]
"""

from xssapp import app
from flask import request

@app.route('/')
@app.route('/index')
def index():
        name = request.args.get('name', 'World')
        return f'<h1>Hello, {name}!</h1>'

