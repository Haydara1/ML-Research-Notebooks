from geometry.container import get_side_length
from geometry.collision import overlap_depth


def calculate_energy(squares, penalty_weight=10.0):

    L = get_side_length(squares)

    total_penalty = 0.0

    for i in range(len(squares)):

        for j in range(i + 1, len(squares)):

            depth = overlap_depth(squares[i], squares[j])

            total_penalty += depth

    return L + penalty_weight * total_penalty
