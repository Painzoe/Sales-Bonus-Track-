from flask import Flask, render_template, request
from calculator import calculate_bonus
from storage import read_records, save_record
from validation import validate_inputs

app = Flask(__name__)


@app.get("/")
def index():
    return render_template("index.html")


@app.get("/api/records")
def records():
    try:
        return read_records()
    except (OSError, ValueError):
        return {"error": "Kayıtlar okunamadı."}, 500


@app.post("/api/calculate")
@app.post("/api/records")
def calculate():
    if not request.is_json:
        return {"error": "JSON gönderin."}, 415

    try:
        data = validate_inputs(request.get_json(silent=True))
    except ValueError as error:
        return {"error": str(error)}, 400

    result = calculate_bonus(data["target"], data["total_sales"], data["returns"])
    if request.path == "/api/calculate":
        return result

    record = {**data, **result}
    try:
        if not save_record(record):
            return {"error": "Bu danışmanın bu ay için kaydı var."}, 409
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        return {"error": "Kayıt yapılamadı."}, 500
    return record, 201
