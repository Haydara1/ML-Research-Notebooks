# Calculates the score.
import math

from geometry.container import get_side_length

def calculate_score(squares):

    n = len(squares)

    if n == 0:
        raise ValueError("Cannot score an empty packing")

    L = get_side_length(squares)

    return L / math.sqrt(n) - 1
