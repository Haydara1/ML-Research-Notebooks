import numpy as np

class TrainingDataset:

    def __init__(self):
        self.features = []
        self.labels = []

    def add_sample(self, features, label):
        self.features.append(features)
        self.labels.append(label)

    def to_numpy(self):
        X = np.array(self.features, dtype=float)
        y = np.array(self.labels, dtype=float)

        return X, y

    def __len__(self):
        return len(self.features)
