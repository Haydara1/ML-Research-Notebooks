import random
import math


def generate_neighbor(squares, temperature=1.0,
    initial_temperature=1.0, max_squares=3):

    ratio = temperature / initial_temperature

    translation_step = 0.2 * ratio
    rotation_step = 0.2 * ratio

    # Select how many squares to modify
    max_squares = min(max_squares, len(squares))
    number_to_modify = random.randint(1, max_squares)

    selected_squares = random.sample(
        squares,
        number_to_modify
    )

    # Modify each selected square independently
    for square in selected_squares:

        move = random.choice(["x", "y", "rotation"])

        if move == "x":
            square.x += random.uniform(
                -translation_step,
                translation_step
            )

        elif move == "y":
            square.y += random.uniform(
                -translation_step,
                translation_step
            )

        elif move == "rotation":
            square.angle += random.uniform(
                -rotation_step,
                rotation_step
            )

            square.angle %= (math.pi / 2)

    return squares