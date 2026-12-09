import math

# Gets the two axes of a square.
def get_axes(corners):

    axes = []

    for i in range(len(corners)):

        p1 = corners[i]
        p2 = corners[(i + 1) % len(corners)]

        # Edge vector
        ex = p2[0] - p1[0]
        ey = p2[1] - p1[1]

        # Perpendicular vector
        ax = -ey
        ay = ex

        # Normalize
        length = math.sqrt(ax * ax + ay * ay)

        ax /= length
        ay /= length

        axes.append((ax, ay))

    return axes


# Projects a vector to a given axis.
def project(corners, axis):

    projections = []

    for x, y in corners:

        value = x * axis[0] + y * axis[1]
        projections.append(value)

    return min(projections), max(projections)


# Checks overlapping.
def overlaps(square_a, square_b, epsilon=1e-10):

    corners_a = square_a.get_corners()
    corners_b = square_b.get_corners()

    axes = get_axes(corners_a) + get_axes(corners_b)

    for axis in axes:

        min_a, max_a = project(corners_a, axis)
        min_b, max_b = project(corners_b, axis)

        overlap = min(max_a, max_b) - max(min_a, min_b)

        # Separated or touching: no interior intersection
        if overlap <= epsilon:
            return False

    return True


# Tells how much two square overlap.
def overlap_depth(square_a, square_b, epsilon=1e-10):

    corners_a = square_a.get_corners()
    corners_b = square_b.get_corners()

    axes = get_axes(corners_a) + get_axes(corners_b)

    depths = []

    for axis in axes:

        min_a, max_a = project(corners_a, axis)
        min_b, max_b = project(corners_b, axis)

        overlap = min(max_a, max_b) - max(min_a, min_b)

        # A separating axis means no collision
        if overlap <= epsilon:
            return 0.0

        depths.append(overlap)

    # Minimum translation distance needed to separate them
    return min(depths)
