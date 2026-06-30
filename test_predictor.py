from predictor import DiamondPredictor

predictor = DiamondPredictor(
    "models/diamond_model_complete.pth"
)

result = predictor.predict(
    r"C:\Users\aniru\OneDrive\Desktop\diamond dataset\web_scraped\emerald\211420-16.jpg"
)

print(result)