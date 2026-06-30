    # label_encoder.py

#shape map
SHAPE_MAP = {
    "cushion": 0,
    "emerald": 1,
    "heart": 2,
    "marquise": 3,
    "oval": 4,
    "pear": 5,
    "princess": 6,
    "round": 7,
}

SHAPE_REVERSE_MAP = {
    v: k for k, v in SHAPE_MAP.items()
}


POLISH_MAP={    
    "EX": 0,
    "VG": 1,
    "GD": 2,
}

POLISH_REVERSE_MAP = {
    v: k for k, v in POLISH_MAP.items()
}


SYMMETRY_MAP={
    "EX": 0,
    "VG": 1,
    "GD": 2,
    "G": 3,
    "F": 4,
    "PR": 5,
}

SYMMETRY_REVERSE_MAP = {
    v: k for k, v in SYMMETRY_MAP.items()
}

FLUORESCENCE_MAP = {
    "N": 0,
    "F": 1,
    "ST": 2,
    "M": 3,
    "VS": 4,
    "VSL": 5,
    "SL": 6,
    "NONE": 7,
    "MED": 8,
    "SLIGHT": 9,
}

FLUORESCENCE_REVERSE_MAP = {
    v: k for k, v in FLUORESCENCE_MAP.items()
}

# =========================
# CUT
# =========================

CUT_MAP = {
    "FG": 0,   # Fair/Good
    "VG": 1,   # Very Good
    "EX": 2,    # Excellent
    "GD": 3,    # Good
    "IDEAL": 4, # Ideal
    "F": 5, # Fancy
}

CUT_REVERSE_MAP = {
    v: k for k, v in CUT_MAP.items()
}


# =========================
# COLOUR
# =========================

COLOUR_MAP = {
    "N": 0,
    "Y-Z": 1,
    "L": 2,
    "M": 3,
    "K": 4,
    "S-T": 5,
    "W-X": 6,
    "U-V": 7,
    "J": 8,
    "FANCY": 9,
    "G": 10,
    "I": 11,
    "H": 12,
    "E": 13,
    "D": 14,
    "F": 15,
    "O-P": 16,
    "Q-R": 17,
}

COLOUR_REVERSE_MAP = {
    v: k for k, v in COLOUR_MAP.items()
}


# =========================
# CLARITY
# =========================

CLARITY_MAP = {
    "SI2": 0,
    "SI1": 1,
    "VS2": 2,
    "VS1": 3,
    "VVS1": 4,
    "VVS2": 5,
    "I2": 6,
    "IF": 7,
    "I1": 8,
    "FL": 9,
}

CLARITY_REVERSE_MAP = {
    v: k for k, v in CLARITY_MAP.items()
}


# =========================
# ENCODERS
# =========================

def encode_cut(label):
    return CUT_MAP[label]


def encode_colour(label):
    return COLOUR_MAP[label]


def encode_clarity(label):
    return CLARITY_MAP[label]


def encode_shape(label):
    return SHAPE_MAP[label]

def encode_polish(label):
    return POLISH_MAP[label]

def encode_symmetry(label):
    return SYMMETRY_MAP[label]

def encode_fluorescence(label):
    return FLUORESCENCE_MAP[label]

# =========================
# DECODERS
# =========================

def decode_cut(idx):
    return CUT_REVERSE_MAP[idx]


def decode_colour(idx):
    return COLOUR_REVERSE_MAP[idx]


def decode_clarity(idx):
    return CLARITY_REVERSE_MAP[idx]


def decode_shape(idx):
    return SHAPE_REVERSE_MAP[idx]

def decode_polish(idx):
    return POLISH_REVERSE_MAP[idx]

def decode_symmetry(idx):
    return SYMMETRY_REVERSE_MAP[idx]

def decode_fluorescence(idx):
    return FLUORESCENCE_REVERSE_MAP[idx]

if __name__ == "__main__":
    import pandas as pd

    dataset_path = r"C:\Users\aniru\OneDrive\Desktop\diamond dataset\web_scraped\dataset.csv"
    df = pd.read_csv(dataset_path)


    unique_cuts = df["cut"].unique()
    unique_colours = df["colour"].unique()
    unique_clarities = df["clarity"].unique()
    unique_shapes = df["shape"].unique()
    unique_polishes = df["polish"].unique()
    unique_symmetries = df["symmetry"].unique()
    unique_fluorescences = df["fluorescence"].unique()

    print(f"unique cuts: {unique_cuts}")
    print(f"number of unique cuts: {len(unique_cuts)}")
    print(f"unique colours: {unique_colours}")
    print(f"number of unique colours: {len(unique_colours)}")
    print(f"unique clarities: {unique_clarities}")
    print(f"number of unique clarities: {len(unique_clarities)}")
    print(f"unique shapes: {unique_shapes}")
    print(f"number of unique shapes: {len(unique_shapes)}")
    print(f"unique polishes: {unique_polishes}")
    print(f"number of unique polishes: {len(unique_polishes)}")
    print(f"unique symmetries: {unique_symmetries}")
    print(f"number of unique symmetries: {len(unique_symmetries)}")
    print(f"unique fluorescences: {unique_fluorescences}")
    print(f"number of unique fluorescences: {len(unique_fluorescences)}")