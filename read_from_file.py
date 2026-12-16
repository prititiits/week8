import random
from utils import clean_my_list


def read_data(file_path):
    with open(file_path, encoding="utf-8") as file:
        items = clean_my_list(file)
    return random.choice(items)
