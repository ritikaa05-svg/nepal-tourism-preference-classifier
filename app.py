from flask import Flask, render_template, request
import pandas as pd

app = Flask(__name__)

VALID_TYPES = ["culture", "adventure", "wildlife", "sightseeing", "history"]

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/analyze", methods=["POST"])
def analyze():
    user_input = request.form["tourism_type"].lower().strip()

    if user_input not in VALID_TYPES:
        return render_template(
            "result.html",
            error="Invalid tourism type! Please enter: culture, adventure, wildlife, sightseeing, or history"
        )

    df = pd.read_excel("data.xlsx")

    df_sorted = df.sort_values(by=user_input, ascending=False)

    results = df_sorted[["pName", user_input]].to_dict(orient="records")

    return render_template(
        "result.html",
        tourism_type=user_input.capitalize(),
        results=results
    )

if __name__ == "__main__":
    app.run(debug=True)
