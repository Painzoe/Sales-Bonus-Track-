import json
from pathlib import Path

file = Path(__file__).with_name("records.json")


def read_records():
    if not file.exists():
        return []
    records = json.loads(file.read_text(encoding="utf-8"))
    if not isinstance(records, list):
        raise ValueError("Geçersiz kayıt dosyası.")
    return records


def clean_name(name):
    return name.strip().replace("İ", "i").replace("I", "ı").lower()


def save_record(record):
    records = read_records()
    for old in records:
        same_name = clean_name(old["name"]) == clean_name(record["name"])
        if same_name and old["month"] == record["month"]:
            return False

    records.append(record)
    file.write_text(json.dumps(records, ensure_ascii=False, indent=2), encoding="utf-8")
    return True
