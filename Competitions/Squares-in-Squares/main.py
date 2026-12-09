from data.generator import generate_dataset

dataset = generate_dataset(
    n_samples=1000,
    n_squares=10,
    temperature=1.0,
    trajectory_length=100
)

X, y = dataset.to_numpy()

print("Dataset size:", len(dataset))
print("Features shape:", X.shape)
print("Labels shape:", y.shape)
print("Positive labels:", y.sum())
print("Positive percentage:", y.mean() * 100)