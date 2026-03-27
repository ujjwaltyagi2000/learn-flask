from flask import Flask

app = Flask(__name__) # instance of Flask class

# __name__ --> dunder
# The __name__ variable in Python is a built-in special variable that holds the name of the current module. Its value depends on how the Python script is executed by the interpreter.

@app.route("/")
# route decorator
# route --> what we type on the browser to land on different pages
# decorator --> adds functionality to existing methods

def hello_world():
    return "<p>Hello, World!</p>"

if __name__ == "__main__":
    app.run(debug=True)