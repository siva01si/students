from flask import Flask, render_template, request, redirect
from db import init_db, add_vote, get_results

app = Flask(__name__)

# Initialize DB
init_db()

@app.route("/")
def home():
    results = get_results()
    return render_template("index.html", results=results)

@app.route("/vote", methods=["POST"])
def vote():
    choice = request.form.get("choice")
    if choice in ["robot", "human"]:
        add_vote(choice)
    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)