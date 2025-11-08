"""
Filename: main.py
Title: M4_Act_2
Description: Demonstrating Cross-Site Scripting (XSS)
Author: Colorado Online
Student Name: [Enter your full name here]
"""

from flask import Flask

app = Flask('XSS Vulnerabe Web App')

from xssapp import routes