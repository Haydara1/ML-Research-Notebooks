
def get_bounds(squares):

    all_corners = []

    for square in squares:
        all_corners.extend(square.get_corners())

    if not all_corners:
        raise ValueError("Cannot calculate bounds of an empty packing")

    x_values = [point[0] for point in all_corners]
    y_values = [point[1] for point in all_corners]

    x_min = min(x_values)
    x_max = max(x_values)

    y_min = min(y_values)
    y_max = max(y_values)

    return x_min, x_max, y_min, y_max


def get_side_length(squares):

    x_min, x_max, y_min, y_max = get_bounds(squares)

    width = x_max - x_min
    height = y_max - y_min

    return max(width, height)
