import math
import random

from geometry.square import Square
from geometry.collision import overlaps

def generate_random(n, max_attempts=10000):

    if n <= 0:
        raise ValueError("n must be positive")

    squares = []

    # Use a generously sized initial container
    L = 2 * math.sqrt(n) + 1

    # Maximum distance from center to a corner
    radius = math.sqrt(0.5)

    for i in range(n):

        placed = False

        for attempt in range(max_attempts):

            # Random position
            x = random.uniform(radius, L - radius)
            y = random.uniform(radius, L - radius)

            # Random orientation
            angle = random.uniform(0, math.pi / 2)

            candidate = Square(x, y, angle)

            # Check collisions
            collision = any(
                overlaps(candidate, existing)
                for existing in squares
            )

            if not collision:

                squares.append(candidate)
                placed = True
                break

        if not placed:
            raise RuntimeError(
                f"Could not place square {i}. "
                "Try increasing L or max_attempts."
            )

    return squares
