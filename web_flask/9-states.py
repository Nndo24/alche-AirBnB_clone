#!/usr/bin/python3
"""Flask app showing states and their cities"""
from flask import Flask, render_template
from models import storage
from models.state import State

app = Flask(__name__)
app.url_map.strict_slashes = False


@app.teardown_appcontext
def teardown(exception):
    """Remove the current session after each request"""
    storage.close()

@app.route('/states', strict_slashes=False)
def states_list():
    """List the states"""
    return render_template('9-states.html',
                           states=storage.all(State).values())

@app.route('/states/<id>', strict_slashes=False)
def state_detail(id):
    """Show one state and its cities"""
    state = storage.all(State).get('State.' + id)
    return render_template('9-states.html', states=None, state=state)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
