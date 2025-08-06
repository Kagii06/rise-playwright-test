import random
from pathlib import Path

def generate_random_title(base="Event"):
    random_number = random.randint(1000, 9999)
    return f"{base}_{random_number}"

color_list = ["#d43480", "#ad159e", "#37b4e1"]
def pick_random_color():
    return random.choice(color_list)
project_dir = Path(__file__).resolve().parent

# Ghép đường dẫn 'images/img3.jpg' từ project
full_image_path = project_dir / "data" / "images" / "img3.jpg"
relative_path = full_image_path.relative_to(project_dir)

event_data = {
    "title": generate_random_title(),
    "description": "Test",
    "location": "Da Nang",
    "start_time": "2:00 AM",
    "end_time": "4:00 AM",
    "client_name": "John",
    "repeat_every": "3",
    "color": pick_random_color(),  # Thêm màu random ở đây
    "file_path": str(relative_path),
}
