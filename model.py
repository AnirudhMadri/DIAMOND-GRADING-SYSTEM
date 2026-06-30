import torch
import torch.nn as nn
from torchvision.models import efficientnet_b0, EfficientNet_B0_Weights


class DiamondModel(nn.Module):
    def __init__(self):
        super().__init__()
        self.backbone = efficientnet_b0(
            weights=EfficientNet_B0_Weights.DEFAULT
        )
        features = self.backbone.classifier[1].in_features
        self.backbone.classifier = nn.Identity()
        self.cut_head = nn.Linear(features, 6)
        self.colour_head = nn.Linear(features, 18)
        self.clarity_head = nn.Linear(features, 10)
        self.shape_head = nn.Linear(features, 8)
        self.polish_head = nn.Linear(features, 3)
        self.symmetry_head = nn.Linear(features, 6)
        self.fluorescence_head = nn.Linear(features, 10)
    
    def forward(self, x):
        features=self.backbone(x)
        cut = self.cut_head(features)
        colour = self.colour_head(features)
        clarity = self.clarity_head(features)
        shape = self.shape_head(features)
        polish = self.polish_head(features)
        symmetry = self.symmetry_head(features)
        fluorescence = self.fluorescence_head(features)
        return cut, colour, clarity, shape, polish, symmetry, fluorescence