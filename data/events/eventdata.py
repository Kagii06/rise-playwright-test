import json
from pathlib import Path
from utils.random_utils import generate_random_title, pick_random_color

project_dir = Path(__file__).resolve().parent
json_path = project_dir / "event_data.json"

with open(json_path, "r") as f:
    base_event_data = json.load(f)

def generate_event_data():
    event = base_event_data.copy()
    event["title"] = generate_random_title(base_event_data.get("title_base", "Event"))
    event["color"] = pick_random_color(base_event_data.get("color_list", []))
    event["file_path"] = str(Path(event["file_path"]).as_posix())
    # Bỏ trường "color_list" ra khỏi event trả về
    event.pop("color_list", None)
    event.pop("title_base", None)
    return event
