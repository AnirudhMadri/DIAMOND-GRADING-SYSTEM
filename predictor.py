import torch
from PIL import Image
import torchvision.transforms as transforms
from model import DiamondModel

from label_encoder import (
    decode_cut,
    decode_colour,
    decode_clarity,
    decode_shape,
    decode_polish,
    decode_symmetry,
    decode_fluorescence
)

from utils import pad_to_square




class DiamondPredictor:
    def __init__(self, model_path):
       
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        print(f"Using device: {self.device}")

        self.model = DiamondModel().to(self.device)
        self.model.load_state_dict(torch.load(model_path, map_location=self.device))
        self.model.eval()
        self.transform = transforms.Compose([
            transforms.Resize((224, 224)),  
            transforms.ToTensor()   
        ]) 

    def preprocess(self, image_path):

        try:
            image = Image.open(image_path).convert("RGB")
        except Exception as e:
            raise Exception(f"Unable to open image: {e}")

        image = pad_to_square(image)

        image = self.transform(image)

        image = image.unsqueeze(0)

        image = image.to(self.device)

        return image

    def get_prediction(self, logits, decoder):

        probabilities = torch.softmax(logits, dim=1)

        confidence, predicted_idx = torch.max(
            probabilities,
            dim=1
        )

        return {
            "value": decoder(predicted_idx.item()),
            "confidence": round(confidence.item() * 100, 2)
        }
    
    def predict(self, image_path):
        image = self.preprocess(image_path)

        with torch.no_grad():

            (
                cut_logits,
                colour_logits,
                clarity_logits,
                shape_logits,
                polish_logits,
                symmetry_logits,
                fluorescence_logits
            ) = self.model(image)

        return {
            "cut": self.get_prediction(
                cut_logits,
                decode_cut
            ),

            "colour": self.get_prediction(
                colour_logits,
                decode_colour
            ),

            "clarity": self.get_prediction(
                clarity_logits,
                decode_clarity
            ),

            "shape": self.get_prediction(
                shape_logits,
                decode_shape
            ),

            "polish": self.get_prediction(
                polish_logits,
                decode_polish
            ),

            "symmetry": self.get_prediction(
                symmetry_logits,
                decode_symmetry
            ),

            "fluorescence": self.get_prediction(
                fluorescence_logits,
                decode_fluorescence
            )
        }
