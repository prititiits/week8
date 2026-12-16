import random


def calculate_hit(name, weapon):
    bonus = random.randint(0, len(weapon))
    return len(name) + bonus
