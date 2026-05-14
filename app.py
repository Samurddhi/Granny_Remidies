from flask import Flask, render_template, request
import json

app = Flask(__name__)

# Load JSON Data
with open(r"healthcaredb.json", "r", encoding="utf-8") as file:
    data = json.load(file)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None

    if request.method == "POST":
        user_input = request.form.get("symptoms", "").lower()

        # Split symptoms by comma
        user_symptoms = [
            s.strip() for s in user_input.split(",") if s.strip()
        ]

        results = {}

        # Search matching symptoms
        for item in data:

            disease = item.get("condition", "")

            db_symptoms = [
                s.lower() for s in item.get("symptoms", [])
            ]

            match_count = 0

            for us in user_symptoms:
                if us in db_symptoms:
                    match_count += 1

            if match_count > 0:
                results[disease] = match_count

        if results:

            # Get best matching disease
            best_disease_name = sorted(
                results.items(),
                key=lambda x: x[1],
                reverse=True
            )[0][0]

            # Get complete disease details
            for item in data:
                if item.get("condition") == best_disease_name:
                    result = item
                    break

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)