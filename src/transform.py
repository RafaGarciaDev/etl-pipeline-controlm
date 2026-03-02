def transform(records: list) -> list:
    result = []
    for r in records:
        result.append({
            "id": r["id"],
            "name": r["name"].strip().upper(),
            "value": round(float(r.get("value", 0)), 2),
            "category": r.get("category", "UNKNOWN").upper(),
            "active": r.get("status", "").lower() == "active"
        })
    return result
