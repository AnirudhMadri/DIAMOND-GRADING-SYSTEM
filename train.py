import torch
import torch.nn as nn
import torch.optim as optim
import pandas as pd
from torch.utils.data import DataLoader
from dataset import DiamondDataset
from model import DiamondModel
import numpy as np


dataset_path = r"C:\Users\aniru\OneDrive\Desktop\diamond dataset\web_scraped\dataset.csv"

df = pd.read_csv(dataset_path)


device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print(f"Using device: {device}")


image_folder = r"C:\Users\aniru\OneDrive\Desktop\diamond dataset"

dataset = DiamondDataset(
    dataframe=df, image_folder=image_folder)


train_loader = DataLoader(
    dataset=dataset,
    batch_size=32,
    shuffle=True,
    pin_memory=True,
)


model = DiamondModel().to(device)

criterion=nn.CrossEntropyLoss()

optimizer = optim.Adam(
    model.parameters(),
    lr=0.001
)

num_epochs = 100
for epoch in range(num_epochs):
    running_loss=0.0

    for images, cuts, colours, clarities, shapes, polishes, symmetries, fluorescences in train_loader:
        images = images.to(device)
        cuts = cuts.to(device)
        colours = colours.to(device)
        clarities = clarities.to(device)
        shapes = shapes.to(device)
        polishes = polishes.to(device)
        symmetries = symmetries.to(device)
        fluorescences = fluorescences.to(device)

        optimizer.zero_grad()
        cut_pred, colour_pred, clarity_pred, shape_pred, polish_pred, symmetry_pred, fluorescence_pred = model(images)

        loss_cut = criterion(
            cut_pred,
            cuts
        )
        loss_colour = criterion(
            colour_pred,
            colours
        )

        loss_clarity = criterion(
            clarity_pred,
            clarities
        )

        loss_shape = criterion(
            shape_pred,
            shapes
        )

        loss_polish = criterion(
            polish_pred,
            polishes
        )

        loss_symmetry = criterion(
            symmetry_pred,
            symmetries
        )

        loss_fluorescence = criterion(
            fluorescence_pred,
            fluorescences
        )

        loss = (
            loss_cut + loss_colour + loss_clarity + loss_shape
            + loss_polish + loss_symmetry + loss_fluorescence
        )



        loss.backward()
        optimizer.step()
        running_loss += loss.item()

    epoch_loss = running_loss / len(train_loader)

    print(
        f"Epoch [{epoch+1}/{num_epochs}] "
        f"Loss: {epoch_loss:.4f}"
    )

torch.save(
    model.state_dict(),
    "models/diamond_model_complete.pth"
)

print("Model saved successfully!")





