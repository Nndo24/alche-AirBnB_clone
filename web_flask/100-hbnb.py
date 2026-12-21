#!/usr/bin/python3
"""Flask app for the full HBNB page"""
from flask import Flask, render_template
from models import storage
from models.state import State
from models.amenity import Amenity
from models.place import Place

app = Flask(__name__)
app.url_map.strict_slashes = False


@app.teardown_appcontext
def teardown(exception):
    """Remove the current session after each request"""
    storage.close()

@app.route('/hbnb', strict_slashes=False)
def hbnb():
    """Show filters and places"""
    return render_template(
        '100-hbnb.html',
        states=storage.all(State).values(),
        amenities=storage.all(Amenity).values(),
        places=storage.all(Place).values())

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
