# AirBnB Clone - MySQL

## Description

This project is a continuation of the AirBnB Clone project developed as part of the African Leadership College of Higher Education (ALCHE) Software Engineering programme.

The project extends the AirBnB command interpreter by introducing MySQL database storage using SQLAlchemy.

It supports two storage engines:

- **FileStorage:** Stores objects in a JSON file.
- **DBStorage:** Stores objects in a MySQL database using SQLAlchemy.

The storage engine can be selected using environment variables.

## Project Structure

| Path | Purpose |
|---|---|
| `console.py` | Command interpreter |
| `models/` | Project models |
| `models/engine/` | Storage engine implementations |
| `tests/` | Unit tests |
| `web_static/` | Static HTML and CSS files |

## Storage Engines

### FileStorage

FileStorage serializes objects into a JSON file and restores them when the console starts.

### DBStorage

DBStorage uses SQLAlchemy to map Python objects to MySQL database tables. It supports adding, retrieving, updating and deleting objects.

## Environment Variables

The project uses the following environment variables:

| Variable | Purpose |
|---|---|
| `HBNB_ENV` | Environment (test or development) |
| `HBNB_MYSQL_USER` | MySQL username |
| `HBNB_MYSQL_PWD` | MySQL password |
| `HBNB_MYSQL_HOST` | MySQL server hostname |
| `HBNB_MYSQL_DB` | Database name |
| `HBNB_TYPE_STORAGE` | Storage type (file or db) |

## Running the Console

Start the console:

```bash
./console.py
```

Non-interactive mode:

```bash
echo "help" | ./console.py
```

## Testing

Run the unit tests:

```bash
python3 -m unittest discover tests
```

## Authors

See the [AUTHORS](AUTHORS) file for the list of contributors.
