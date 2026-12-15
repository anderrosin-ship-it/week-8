import random
from utils import clean_my_list


def read_data(file_path):
    """Loeb tekstifailist andmed ja tagastab juhusliku elemendi."""
    with open(file_path, "r", encoding="utf-8") as f:
        data = f.readlines()
    clean_data = clean_my_list(data)
    return random.choice(clean_data)
