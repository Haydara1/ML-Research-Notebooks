
import math
import random
import copy

from evaluation.objective import calculate_energy
from evaluation.validation import validate_packing
from geometry.container import get_side_length
from algorithms.neighbors import generate_neighbor

def simulated_annealing(initial_squares, neighbor_function = generate_neighbor, initial_temperature=1.0,
    cooling_rate=0.995, min_temperature=0.001, iterations_per_temperature=100,
    penalty_weight=10.0, return_history=False
):
    # Make a copy so we don't modify the original configuration
    current = copy.deepcopy(initial_squares)

    current_energy = calculate_energy(
        current,
        penalty_weight
    )

    # Keep track of the best valid configuration
    best = None
    best_length = float("inf")

    if validate_packing(current):
        best = copy.deepcopy(current)
        best_length = get_side_length(current)

    temperature = initial_temperature

    history = []

    # Main optimization loop
    while temperature > min_temperature:

        for _ in range(iterations_per_temperature):

            # 1. Generate a neighboring configuration
            candidate = neighbor_function(
                copy.deepcopy(current),
                temperature=temperature,
                initial_temperature=initial_temperature
            )

            # 2. Calculate its energy
            candidate_energy = calculate_energy(
                candidate,
                penalty_weight
            )

            # 3. Calculate energy difference
            delta = candidate_energy - current_energy

            # 4. Decide whether to accept the candidate
            if delta < 0:
                accept = True
            else:
                probability = math.exp(-delta / temperature)
                accept = random.random() < probability

            # 5. Update current configuration
            if accept:
                current = candidate
                current_energy = candidate_energy

            # 6. Keep track of the best VALID configuration
            if validate_packing(current):
                current_length = get_side_length(current)

                if current_length < best_length:
                    best = copy.deepcopy(current)
                    best_length = current_length

        # 7. Cool down
        temperature *= cooling_rate
        history.append(best_length)

    if return_history:
        return best, history

    return best