# Flask — Quick Notes

## What is Flask?
Flask is a **lightweight Python web framework** used to build web applications and APIs.  
It is called a *microframework* because it provides the core features needed for web development without many built-in dependencies.

Common uses:
- Building web apps
- Creating REST APIs
- Backend for small to medium projects
- Prototyping

---

## Basic Flask App

```python
from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello_world():
    return "<p>Hello, World!</p>"

if __name__ == "__main__":
    app.run(debug=True)
```

## Method 2 — Run using Environment Variable (Flask CLI)

1. Set the Flask app:

```
export FLASK_APP=app.py
```

(Optional: enable debug mode)

```
export FLASK_ENV=development
```

2. Run the server:

```
flask run
```

3. Open in browser:

http://127.0.0.1:5000

## Why `debug=True`?

`debug=True` enables **debug mode** in Flask during development.

It does three useful things:

1. **Auto Reload**
   - Flask automatically restarts the server when you change code.
   - No need to stop and run the app again.

2. **Detailed Error Page**
   - Shows a full traceback in the browser if an error occurs.
   - Helps quickly find bugs.

3. **Debugger Console**
   - Allows interactive debugging when an error happens.

Example:

```python
app.run(debug=True)