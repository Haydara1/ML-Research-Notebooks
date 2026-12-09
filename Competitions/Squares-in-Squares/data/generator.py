import copy
import math
import random

from evaluation.validation import validate_packing
from geometry.container import get_side_length
from data.training_data import TrainingDataset
from algorithms.simulated_annealing import calculate_energy
from algorithms.random_packing import generate_random


def generate_sample(squares, temperature=1.0):

    current_length = get_side_length(squares)

    # Select a square
    square_index = random.randrange(len(squares))
    square = squares[square_index]

    # Describe the proposed action
    move = random.choice(["x", "y", "rotation"])

    step = random.uniform(-0.2, 0.2)

    # Create a candidate without modifying the original
    candidate = copy.deepcopy(squares)
    selected = candidate[square_index]

    if move == "x":
        selected.x += step

    elif move == "y":
        selected.y += step

    else:
        selected.angle = (
            selected.angle + step
        ) % (math.pi / 2)

    # Evaluate the candidate
    valid = validate_packing(candidate)

    candidate_length = get_side_length(candidate)

    # Define the label
    current_energy = calculate_energy(squares)
    candidate_energy = calculate_energy(candidate)

    label = int(candidate_energy < current_energy)

    # Build the input features
    features = [
        square.x,
        square.y,
        math.sin(4 * square.angle),
        math.cos(4 * square.angle),
        int(move == "x"),
        int(move == "y"),
        int(move == "rotation"),
        step,
        temperature,
        current_length
    ]

    return features, label, candidate, candidate_length

def generate_dataset(
    n_samples=1000,
    n_squares=10,
    temperature=1.0,
    trajectory_length=100
):

    dataset = TrainingDataset()

    n_trajectories = math.ceil(
        n_samples / trajectory_length
    )

    for i in range(n_trajectories):

        trajectory = generate_trajectory(
            n_squares=n_squares,
            n_steps=trajectory_length,
            temperature=temperature
        )

        for features, label in zip(
            trajectory.features,
            trajectory.labels
        ):
            if len(dataset) >= n_samples:
                break

            dataset.add_sample(features, label)

        print(
            f"Generated trajectory "
            f"{i + 1}/{n_trajectories}"
        )

    return dataset

def generate_trajectory(
    n_squares=10,
    n_steps=100,
    temperature=1.0
):

    squares = generate_random(n_squares)

    dataset = TrainingDataset()

    current_energy = calculate_energy(squares)

    for _ in range(n_steps):

        features, label, candidate, candidate_energy = generate_sample(
            squares,
            temperature=temperature
        )

        dataset.add_sample(features, label)

        delta = candidate_energy - current_energy

        if delta < 0:
            accept = True
        else:
            probability = math.exp(-delta / temperature)
            accept = random.random() < probability

        if accept:
            squares = candidate
            current_energy = candidate_energy

    return dataset