#!/usr/bin/python3
"""Flask app: task 2"""
from flask import Flask

app = Flask(__name__)
app.url_map.strict_slashes = False

@app.route('/', strict_slashes=False)
def hello():
    """Greet HBNB"""
    return 'Hello HBNB!'

@app.route('/hbnb', strict_slashes=False)
def hbnb():
    """Display HBNB"""
    return 'HBNB'

@app.route('/c/<text>', strict_slashes=False)
def c_text(text):
    """Display C and text"""
    return 'C ' + text.replace('_', ' ')

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
