import torch
import torch.nn as nn
import torch.optim as optim


def train_model(model, train_loader, epochs=100, learning_rate=0.001):

    criterion = nn.BCELoss()
    optimizer = optim.Adam(
        model.parameters(),
        lr=learning_rate
    )

    for epoch in range(epochs):

        model.train()
        total_loss = 0

        for features, labels in train_loader:

            # Reset gradients
            optimizer.zero_grad()

            # Forward propagation
            predictions = model(features)

            # Calculate loss
            loss = criterion(predictions, labels)

            # Backpropagation
            loss.backward()

            # Update weights
            optimizer.step()

            total_loss += loss.item()

        average_loss = total_loss / len(train_loader)

        if (epoch + 1) % 10 == 0:
            print(
                f"Epoch [{epoch + 1}/{epochs}], "
                f"Loss: {average_loss:.4f}"
            )

    return model