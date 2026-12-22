import numpy as np

colors = {
    "Red": [255, 0, 0],
    "Green": [0, 255, 0],
    "Blue": [0, 0, 255],
    "Yellow": [255, 255, 0],
    "Orange": [255, 128, 0],
    "Purple": [128, 0, 128],
    "White": [255, 255, 255],
    "Black": [0, 0, 0]
}

tests = [
    ("Red", [240, 10, 5]),
    ("Green", [5, 240, 10]),
    ("Blue", [10, 5, 240]),
    ("Yellow", [245, 240, 10]),
    ("Orange", [245, 125, 10]),
    ("Purple", [120, 10, 125]),
    ("White", [245, 245, 245]),
    ("Black", [10, 10, 10])
]

correct = 0

for expected, pixel in tests:
    rgb = np.array(pixel, dtype=float)

    predicted = min(
        colors,
        key=lambda c: np.linalg.norm(rgb - colors[c])
    )

    if predicted == expected:
        correct += 1

    print("Expected:", expected, "| Detected:", predicted)

accuracy = correct / len(tests) * 100

print("------------------------")
print("Correct:", correct, "/", len(tests))
print(f"Accuracy: {accuracy:.2f}%")