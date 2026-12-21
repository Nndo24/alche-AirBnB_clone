# AirBnB Flask Web App

This directory contains Flask examples and pages for the AirBnB clone project. Each numbered Python file is a standalone application for a project task.

## Requirements

- Python 3
- Flask
- The project modules and storage configuration from the repository root

Install Flask in your active environment if needed:

```bash
python3 -m pip install Flask
```

Run a page from the repository root so Python can import the project's `models` package. For example:

```bash
python3 web_flask/0-hello_route.py
```

The server listens on `http://localhost:5000` by default. Stop it with `Ctrl-C`. Most scripts use port 5000, so run one app at a time.

## Routes

| Script | Route | Purpose |
| --- | --- | --- |
| `0-hello_route.py` | `/` | Returns a greeting. |
| `1-hbnb_route.py` | `/hbnb` | Renders the basic HBNB page. |
| `2-c_route.py` | `/c/<text>` | Displays the supplied text in the route response. |
| `3-python_route.py` | `/python/<text>` | Displays the supplied text, with a default value. |
| `4-number_route.py` | `/number/<n>` | Displays an integer route parameter. |
| `5-number_template.py` | `/number_template/<n>` | Renders the number template. |
| `6-number_odd_or_even.py` | `/number_odd_or_even/<n>` | Renders whether a number is odd or even. |
| `7-states_list.py` | `/states_list` | Renders the states list. |
| `8-cities_by_states.py` | `/cities_by_states` | Renders states with their cities. |
| `9-states.py` | `/states/<id>` | Renders a state selected by ID. |
| `10-hbnb_filters.py` | `/hbnb_filters` | Renders state and amenity filters. |
| `100-hbnb.py` | `/hbnb` | Renders the full HBNB page with states, amenities, and places. |

## Templates and data

HTML templates are in `templates/`. The state and city pages use the project storage layer, so configure the storage backend and database environment as described in the repository's top-level README before running them. The filter and full HBNB pages also need state, amenity, and place data in that storage backend.
