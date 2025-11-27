from flask import Flask, request, jsonify
import json
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

with open("diseases.json", "r") as file:
    diseases = json.load(file)["diseases"]

severity_weights = {"mild": 0.5, "moderate": 1, "severe": 1.5}

@app.route("/")
def home():
    return {"message": "Medical Expert System API is running!!!!"}


@app.route("/diagnose", methods=["POST"])
def diagnose():
    data = request.json
    user_symptoms = data.get("symptoms", [])

    results = []
    for disease in diseases:
        disease_symptoms = [s.lower() for s in disease["symptoms"]]
        matched = [s for s in user_symptoms if s["name"].lower() in disease_symptoms]

        if matched:
            match_score = sum(severity_weights.get(s["severity"],1) for s in matched)
            total_score = len(disease_symptoms)
            match_percent = (match_score / total_score) * 100
            results.append({
                "name": disease["name"],
                "matched_symptoms": [s["name"] for s in matched],
                "match_percent": round(match_percent, 2),
                "treatments": disease["treatments"],
                "explanation": disease["explanation"]
            })

    results = sorted(results, key=lambda x: x["match_percent"], reverse=True)[:5]
    return jsonify(results)

if __name__ == "__main__":
    app.run(debug=True)