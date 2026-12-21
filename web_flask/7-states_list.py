#!/usr/bin/python3
"""Flask app listing states_list"""
from flask import Flask, render_template
from models import storage
from models.state import State

app = Flask(__name__)
app.url_map.strict_slashes = False


@app.teardown_appcontext
def teardown(exception):
    """Remove the current session after each request"""
    storage.close()

@app.route('/states_list', strict_slashes=False)
def states_list():
    """List the states"""
    return render_template('7-states_list.html',
                           states=storage.all(State).values())

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
