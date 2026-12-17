from flask import Flask, render_template, request, session, redirect
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY")


@app.route("/", methods=["GET", "POST"])
def index():
    session.permanent = False
    msg="Hello, find the correct number! (0 - 50)"
    title="PythonAnywhere test"
    if request.method == "POST" and "ageinput" in request.form:
        if request.form.get("ageinput") == os.getenv("NUMBER"):
            session['reponse'] = "true"
            return redirect("/")
        else:
             session['reponse'] = "false"
             return redirect("/")
    return render_template("index.html", msg=msg, title=title, rep=session.get("reponse"))

if __name__ == "__main__":
    app.run(debug=True)