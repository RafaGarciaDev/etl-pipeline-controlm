import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../src"))
from transform import transform

RAW = [
    {"id": "001", "name": "  produto a ", "value": "150.5", "category": "electronics", "status": "active"},
    {"id": "002", "name": "produto b", "value": "89.99", "category": "clothing", "status": "inactive"},
]

def test_name_stripped_and_uppercased():
    result = transform(RAW)
    assert result[0]["name"] == "PRODUTO A"

def test_value_rounded():
    result = transform(RAW)
    assert result[0]["value"] == 150.5

def test_category_uppercased():
    result = transform(RAW)
    assert result[0]["category"] == "ELECTRONICS"

def test_active_true():
    result = transform(RAW)
    assert result[0]["active"] == True

def test_active_false():
    result = transform(RAW)
    assert result[1]["active"] == False

def test_missing_category_defaults():
    data = [{"id": "003", "name": "X", "value": "10", "status": "active"}]
    result = transform(data)
    assert result[0]["category"] == "UNKNOWN"
