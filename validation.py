import math
import re


def validate_inputs(data):
    if not isinstance(data, dict):
        raise ValueError("Satış bilgileri bir JSON nesnesi olmalıdır.")

    name = data.get("name")
    if not isinstance(name, str) or not name.strip():
        raise ValueError("Satış danışmanının adı boş olamaz.")

    month = data.get("month")
    if (
        not isinstance(month, str)
        or not re.fullmatch(r"[0-9]{4}-(0[1-9]|1[0-2])", month)
        or month.startswith("0000-")
    ):
        raise ValueError("Satış ayını YYYY-AA biçiminde girin.")

    amounts = {}
    labels = {
        "target": "Aylık satış hedefi",
        "total_sales": "Toplam satış",
        "returns": "İade ve iptal tutarı",
    }
    for field, label in labels.items():
        amount = data.get(field)
        if type(amount) not in (int, float):
            raise ValueError(f"{label} sayı olmalıdır.")
        try:
            finite = math.isfinite(amount)
        except OverflowError:
            finite = False
        if not finite:
            raise ValueError(f"{label} sonlu bir sayı olmalıdır.")
        amounts[field] = amount

    if amounts["target"] <= 0:
        raise ValueError("Aylık satış hedefi sıfırdan büyük olmalıdır.")
    if amounts["total_sales"] < 0 or amounts["returns"] < 0:
        raise ValueError("Satış ve iade tutarları negatif olamaz.")
    if amounts["returns"] > amounts["total_sales"]:
        raise ValueError("İade ve iptal tutarı toplam satıştan fazla olamaz.")

    return {"name": name.strip(), "month": month, **amounts}
