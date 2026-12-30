import numpy as np
import csv
import json
from pathlib import Path
from urllib.request import urlopen

folder = Path(__file__).resolve().parent

# Load existing IMDB dataset
data = np.load(folder / "imdb.npz", allow_pickle=True)

# Download word index
url = "https://storage.googleapis.com/tensorflow/tf-keras-datasets/imdb_word_index.json"

with urlopen(url) as response:
    word_index = json.load(response)

reverse_index = {
    int(value): word for word, value in word_index.items()
}

def decode_review(review):
    return " ".join(
        reverse_index.get(int(word), "unknown")
        if int(word) + 3 < 10000 else "unknown"
        for word in review
    )

# Create train.csv and test.csv
for split in ["train", "test"]:
    with open(folder / f"{split}.csv", "w",
              newline="", encoding="utf-8") as file:

        writer = csv.writer(file)
        writer.writerow(["Review", "Sentiment"])

        for review, label in zip(
            data[f"x_{split}"], data[f"y_{split}"]
        ):
            writer.writerow([decode_review(review), int(label)])

    print(f"{split}.csv created successfully")

data.close()