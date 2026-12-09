import torch
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix
)


def evaluate_model(model, test_loader):

    model.eval()

    all_predictions = []
    all_labels = []

    with torch.no_grad():

        for features, labels in test_loader:

            probabilities = model(features)

            predictions = (probabilities >= 0.5).float()

            all_predictions.extend(predictions.numpy())
            all_labels.extend(labels.numpy())

    all_predictions = [int(x[0]) for x in all_predictions]
    all_labels = [int(x[0]) for x in all_labels]

    print("Accuracy:", accuracy_score(all_labels, all_predictions))
    print("Precision:", precision_score(all_labels, all_predictions, zero_division=0))
    print("Recall:", recall_score(all_labels, all_predictions, zero_division=0))
    print("F1:", f1_score(all_labels, all_predictions, zero_division=0))
    print("Confusion matrix:")
    print(confusion_matrix(all_labels, all_predictions))