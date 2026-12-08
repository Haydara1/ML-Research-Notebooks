
from algorithms.grid import generate_grid
from evaluation.score import calculate_score
from evaluation.validation import validate_packing
from visualization.plot import plot_packing

n = 10

squares = generate_grid(n)

valid = validate_packing(squares)
score = calculate_score(squares)

print("Valid:", valid)
print("Score:", score)

plot_packing(
    squares,
    title=f"Grid Packing - n={n}, Score={score:.4f}"
)
