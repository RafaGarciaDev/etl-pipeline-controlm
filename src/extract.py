import json, os

MOCK_PATH = os.path.join(os.path.dirname(__file__), "../mock_data/source_data.json")

def extract() -> list:
    with open(MOCK_PATH) as f:
        return json.load(f)["records"]
