import cv2
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

path = Path(__file__).parent / "images" / "sample.jpg"
image = cv2.imread(str(path))

if image is None:
    raise FileNotFoundError("Image not found")

rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
pixels = rgb.reshape(-1, 3).astype(float)

names = ["Red", "Green", "Blue", "Yellow",
         "Orange", "Purple", "White", "Black"]

palette = np.array([
    [255, 0, 0], [0, 255, 0], [0, 0, 255],
    [255, 255, 0], [255, 128, 0], [128, 0, 128],
    [255, 255, 255], [0, 0, 0]
])

distance = np.linalg.norm(
    pixels[:, None, :] - palette[None, :, :], axis=2
)
nearest = np.argmin(distance, axis=1)
counts = np.bincount(nearest, minlength=len(names))
percent = counts / counts.sum() * 100

plt.bar(names, percent, color=names)
plt.ylabel("Percentage (%)")
plt.title("Color Distribution")
plt.tight_layout()
plt.savefig(Path(__file__).parent / "color_chart.png")
plt.show()