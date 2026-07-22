from flask import Flask, render_template, request
from checker import check_password_strength

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    score = None
    strength = None
    suggestions = []

    if request.method == "POST":
        password = request.form["password"]
        score, strength, suggestions = check_password_strength(password)

    return render_template(
        "index.html",
        score=score,
        strength=strength,
        suggestions=suggestions
    )

if __name__ == "__main__":
    app.run(debug=True)
    