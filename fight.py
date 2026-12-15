import random


def calculate_hit(name, weapon):
    """Arvutab tegelase löögijõu nime ja relva pikkuse põhjal."""
    baas = len(name)
    boonus = random.randint(0, len(weapon))
    return baas + boonus
