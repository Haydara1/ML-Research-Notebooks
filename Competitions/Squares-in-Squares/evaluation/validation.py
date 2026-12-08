from geometry.collision import overlaps

def validate_packing(squares):

    n = len(squares)

    if n == 0:
        return False

    # Check every unique pair
    for i in range(n):
        for j in range(i + 1, n):

            if overlaps(squares[i], squares[j]):
                return False

    return True
