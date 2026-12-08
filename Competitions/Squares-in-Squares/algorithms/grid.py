import math

from geometry.square import Square

def generate_grid(n):

    if n <= 0:
        raise ValueError("n must be positive")

    # Calculate grid dimensions
    columns = math.ceil(math.sqrt(n))
    rows = math.ceil(n / columns)

    squares = []

    for i in range(n):

        # Calculate row and column
        row = i // columns
        column = i % columns

        # Place square at the center of its grid cell
        x = column + 0.5
        y = row + 0.5

        squares.append(Square(x, y, 0))

    return squares
