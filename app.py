from flask import Flask, render_template, request, session, redirect
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY")


@app.route("/", methods=["GET", "POST"])
def index():
    msg="Hello, find the correct number! (0 - 50)"
    title="PythonAnywhere test"
    response = False
    if request.method == "POST" and "ageinput" in request.form:
        if request.form.get("ageinput") == os.getenv("NUMBER"):
            response = "true"
            return redirect("/")
        else:
             response = "false"
             return redirect("/")
    return render_template("index.html", msg=msg, title=title, rep=response)

if __name__ == "__main__":
    app.run(debug=True)