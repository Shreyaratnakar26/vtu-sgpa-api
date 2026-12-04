"""VTU SGPA Calculator API - small REST service used for the DevOps PBL pipeline."""
import os
import socket

from flask import Flask, jsonify, request

app = Flask(__name__)

APP_VERSION = os.environ.get("APP_VERSION", "v1")

# VTU 2022-scheme grade points
GRADE_POINTS = {"O": 10, "A+": 9, "A": 8, "B+": 7, "B": 6, "C": 5, "P": 4, "F": 0}


def calculate_sgpa(subjects):
    """subjects: list of {"name": str, "credits": number > 0, "grade": str}.

    SGPA = sum(credits * grade_point) / sum(credits). Raises ValueError on bad input.
    """
    if not isinstance(subjects, list) or not subjects:
        raise ValueError("Provide a non-empty 'subjects' list.")
    total_credits = 0.0
    weighted = 0.0
    for s in subjects:
        if not isinstance(s, dict):
            raise ValueError("Each subject must be an object.")
        credits = s.get("credits")
        grade = str(s.get("grade", "")).strip().upper()
        if isinstance(credits, bool) or not isinstance(credits, (int, float)) or credits <= 0:
            raise ValueError("'credits' must be a positive number.")
        if grade not in GRADE_POINTS:
            raise ValueError(f"Invalid grade '{grade}'. Use one of {list(GRADE_POINTS)}.")
        total_credits += credits
        weighted += credits * GRADE_POINTS[grade]
    return round(weighted / total_credits, 2), total_credits


def _meta():
    return {"served_by": socket.gethostname(), "version": APP_VERSION}


@app.get("/")
def home():
    return jsonify({"message": "VTU SGPA API is running", **_meta()}), 200


@app.get("/health")
def health():
    return jsonify({"status": "healthy", **_meta()}), 200


@app.get("/grades")
def grades():
    return jsonify(GRADE_POINTS), 200


@app.post("/sgpa")
def sgpa():
    data = request.get_json(silent=True) or {}
    try:
        value, credits = calculate_sgpa(data.get("subjects"))
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400
    return jsonify({"sgpa": value, "total_credits": credits, **_meta()}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
