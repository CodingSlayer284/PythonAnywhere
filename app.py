from flask import Flask, render_template

app = Flask(__name__)
msg="Hello from Python!"
title="PythonAnywhere test"

@app.route("/")
def index():
    return render_template('index.html', msg=msg, title=title)

if __name__ == "__main__":
    app.run(debug=True)