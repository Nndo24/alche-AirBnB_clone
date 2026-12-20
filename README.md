# AirBnB Clone - The Console

## Description

This project is a simplified clone of the AirBnB web application, built as part
of the African Leadership College of Higher Education (ALCHE) software engineering program. It
provides a command interpreter to create, retrieve, update, and destroy
AirBnB objects, backed by a custom storage engine that serializes instances to
a JSON file and deserializes them when the console starts.

## Project Structure

| Path | Purpose |
|---|---|
| `console.py` | The command interpreter (entry point) |
| `models/base_model.py` | `BaseModel`: defines `id`, `created_at`, `updated_at`, `save()`, `to_dict()` |
| `models/user.py`, `state.py`, `city.py`, `amenity.py`, `place.py`, `review.py` | Classes that inherit from `BaseModel` |
| `models/engine/file_storage.py` | `FileStorage`: JSON serialization/deserialization |
| `tests/` | Unit tests |
| `web_static/` | Static HTML/CSS files |

## The Command Interpreter

The interpreter works like a shell, limited to managing the project's objects.
It lets you:

- Create a new object (e.g. a new `User` or a new `Place`)
- Retrieve an object from the JSON file
- Perform operations on objects
- Update attributes of an object
- Destroy an object

### How to Start It

```
$ git clone repository
$ cd alche-AirBnB_clone
$ chmod +x console.py
```

Interactive mode:

```
$ ./console.py
(hbnb)
```

Non-interactive mode:

```
$ echo "help" | ./console.py
(hbnb)
$
```

### How to Use It

| Command | Usage | Description |
|---|---|---|
| `help` | `help` or `help <command>` | Lists commands or shows documentation for one |
| `create` | `create <class>` | Creates a new instance, saves it, and prints its `id` |
| `show` | `show <class> <id>` | Prints the string representation of an instance |
| `destroy` | `destroy <class> <id>` | Deletes an instance |
| `all` | `all` or `all <class>` | Prints all instances, or all instances of one class |
| `update` | `update <class> <id> <attribute> "<value>"` | Updates or adds an attribute on an instance |
| `quit` | `quit` | Exits the console |
| `EOF` | `Ctrl+D` | Exits the console |

Valid classes: `BaseModel`, `User`, `State`, `City`, `Amenity`, `Place`, `Review`.

### Examples

```
$ ./console.py
(hbnb) help

Documented commands (type help <topic>):
========================================
EOF  all  create  destroy  help  quit  show  update

(hbnb) create BaseModel
49faff9a-6318-4454-9b8f-27a123b22c60
(hbnb) show BaseModel 49faff9a-6318-4454-9b8f-27a123b22c60
[BaseModel] (49faff9a-6318-4454-9b8f-27a123b22c60) {'id': '49faff9a-6318-4454-9b8f-27a123b22c60', 'created_at': datetime.datetime(2026, 12, 20, 9, 0, 0, 123456), 'updated_at': datetime.datetime(2026, 12, 20, 9, 0, 0, 123456)}
(hbnb) update BaseModel 49faff9a-6318-4454-9b8f-27a123b22c60 name "My_First_Model"
(hbnb) all BaseModel
["[BaseModel] (49faff9a-6318-4454-9b8f-27a123b22c60) {'id': '49faff9a-6318-4454-9b8f-27a123b22c60', 'name': 'My_First_Model', ...}"]
(hbnb) destroy BaseModel 49faff9a-6318-4454-9b8f-27a123b22c60
(hbnb) show BaseModel 49faff9a-6318-4454-9b8f-27a123b22c60
** no instance found **
(hbnb) quit
$
```

### Error Messages

| Situation | Message |
|---|---|
| Missing class name | `** class name missing **` |
| Unknown class | `** class doesn't exist **` |
| Missing id | `** instance id missing **` |
| Unknown id | `** no instance found **` |
| Missing attribute name | `** attribute name missing **` |
| Missing value | `** value missing **` |

## Testing

```
$ python3 -m unittest discover tests
```

## Authors

See [AUTHORS](AUTHORS) for the list of contributors.
## Description
This project is the first step towards building a full web application: an
AirBnB clone. This part implements a command interpreter to manage AirBnB
objects using a custom serialization/deserialization engine.

## Description of the Command Interpreter
The command interpreter allows you to:
- Create a new object (ex: a new User or a new Place)
- Retrieve an object from a file
- Do operations on objects
- Update attributes of an object
- Destroy an object

## How to Start It
Interactive mode:
$ ./console.py
(hbnb)

Non-interactive mode:
$ echo "help" | ./console.py
(hbnb)

## How to Use It
(hbnb) help

Documented commands (type help <topic>):
========================================
EOF  help  quit

(hbnb) create BaseModel
49faff9a-6318-4454-9b8f-27a123b22c60
(hbnb) quit
$
