import json
from pathlib import Path

def read_json(data_file: str):
    return json.load(open(Path(__file__).parent.parent / "data" / data_file))