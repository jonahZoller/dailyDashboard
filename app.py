from flask import Flask, render_template
from datetime import date
from dashboard import getEvents

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html", events=getEvents(), today=date.today())

if __name__ == "__main__":
    app.run(debug=True)