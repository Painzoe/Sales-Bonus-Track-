import json
from pathlib import Path

RECORDS_FILE = Path(__file__).parent / "records.json"


def load_records():
    if not RECORDS_FILE.exists():
        return []
    return json.loads(RECORDS_FILE.read_text(encoding="utf-8"))


def add_record(record):
    records = load_records()
    records.append(record)
    RECORDS_FILE.write_text(
        json.dumps(records, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return record
