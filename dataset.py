from torch.utils.data import Dataset
from PIL import Image
import torchvision.transforms as transforms
from label_encoder import *
import pandas as pd
from  utils import pad_to_square

dataset_path = r"C:\Users\aniru\OneDrive\Desktop\diamond dataset\web_scraped\dataset.csv"

df = pd.read_csv(dataset_path)


image_folder = r"C:\Users\aniru\OneDrive\Desktop\diamond dataset"

class DiamondDataset(Dataset):

    def __init__(self, dataframe, image_folder):
        self.df = dataframe
        self.image_folder = image_folder

        self.transform = transforms.Compose([
            transforms.Resize((224, 224)),
            transforms.ToTensor()
        ])

    def __len__(self):
        return len(self.df)

    def __getitem__(self, idx):
        row = self.df.iloc[idx]

        img = Image.open(
            f"{self.image_folder}/{row['path_to_img']}"
        )
        padded_img = pad_to_square(img)
        img = self.transform(padded_img)

        return (
            img,
            encode_cut(row['cut']),
            encode_colour(row['colour']),
            encode_clarity(row['clarity']),
            encode_shape(row['shape']),
            encode_polish(row['polish']),
            encode_symmetry(row['symmetry']),
            encode_fluorescence(row['fluorescence'])
        )

    

dataset = DiamondDataset(df, image_folder)

img, cut, colour, clarity, shape, polish, symmetry, fluorescence = dataset[0]


print(img.shape)
print(cut)
print(colour)
print(clarity)
print(shape)
print(polish)
print(symmetry)
print(fluorescence)
