
import time

from algorithms.simulated_annealing import simulated_annealing
from geometry.container import get_side_length
from evaluation.validation import validate_packing


def benchmark_optimizer(
    initial_squares,
    neighbor_function,
    **optimizer_params
):
    initial_length = get_side_length(initial_squares)

    start_time = time.perf_counter()

    best = simulated_annealing(
        initial_squares,
        neighbor_function=neighbor_function,
        **optimizer_params
    )

    execution_time = time.perf_counter() - start_time

    if best is None:
        return {
            "initial_length": initial_length,
            "final_length": None,
            "valid": False,
            "execution_time": execution_time,
            "improvement": None
        }

    final_length = get_side_length(best)
    valid = validate_packing(best)

    improvement = (
        (initial_length - final_length) / initial_length * 100
    )

    return {
        "initial_length": initial_length,
        "final_length": final_length,
        "valid": valid,
        "execution_time": execution_time,
        "improvement": improvement
    }
