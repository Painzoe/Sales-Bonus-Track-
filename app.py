import math

from flask import Flask, jsonify, render_template, request

from calculator import calculate_result
from storage import add_record, load_records
from validation import validate_inputs

app = Flask(__name__)


def calculate_from_request():
    """İstekteki JSON'u doğrular ve hesaplar. Hatalı girdide ValueError fırlatır."""
    inputs = validate_inputs(request.get_json(silent=True))
    try:
        result = calculate_result(
            inputs["target"], inputs["total_sales"], inputs["returns"]
        )
    except OverflowError:
        raise ValueError("Girilen tutarlar hesaplanamayacak kadar büyük.")
    numbers = [value for value in result.values() if isinstance(value, float)]
    if not all(math.isfinite(number) for number in numbers):
        raise ValueError("Girilen tutarlar hesaplanamayacak kadar büyük.")
    return inputs, result


@app.errorhandler(ValueError)
def handle_invalid_input(error):
    return jsonify({"error": str(error)}), 400


@app.get("/")
def index():
    return render_template("index.html")


@app.post("/api/calculate")
def calculate():
    _, result = calculate_from_request()
    return jsonify(result), 200


@app.post("/api/records")
def create_record():
    inputs, result = calculate_from_request()
    record = add_record({**inputs, **result})
    return jsonify(record), 201


@app.get("/api/records")
def list_records():
    return jsonify(load_records()), 200
