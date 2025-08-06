import random

def generate_random_title(base="Event"):
    random_number = random.randint(1000, 9999)
    return f"{base}_{random_number}"

def pick_random_color(color_list):
    return random.choice(color_list)
