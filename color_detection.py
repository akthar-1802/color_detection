import cv2
import numpy as np
from pathlib import Path

# Load image
image_path = Path(__file__).parent / "images" / "sample.jpg"
image = cv2.imread(str(image_path))

if image is None:
    print("Image not found. Check images/sample.jpg")
    exit()

# Color names and RGB values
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

# Detect color when clicking
def detect_color(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        b, g, r = image[y, x]

        rgb = np.array([r, g, b], dtype=float)

        name = min(
            colors,
            key=lambda c: np.linalg.norm(rgb - colors[c])
        )

        pixel = np.uint8([[[b, g, r]]])
        hsv = cv2.cvtColor(pixel, cv2.COLOR_BGR2HSV)[0, 0]

        print("Color:", name)
        print("RGB:", int(r), int(g), int(b))
        print("HSV:", hsv)
        print("----------------")

# Slider function
def nothing(value):
    pass

cv2.namedWindow("Color Detection")
cv2.setMouseCallback("Color Detection", detect_color)

cv2.namedWindow("Sliders")

cv2.createTrackbar("Hue Low", "Sliders", 0, 179, nothing)
cv2.createTrackbar("Hue High", "Sliders", 179, 179, nothing)
cv2.createTrackbar("Sat Low", "Sliders", 100, 255, nothing)
cv2.createTrackbar("Value Low", "Sliders", 100, 255, nothing)

hsv_image = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

while True:
    h_low = cv2.getTrackbarPos("Hue Low", "Sliders")
    h_high = cv2.getTrackbarPos("Hue High", "Sliders")
    s_low = cv2.getTrackbarPos("Sat Low", "Sliders")
    v_low = cv2.getTrackbarPos("Value Low", "Sliders")

    lower = np.array([h_low, s_low, v_low], dtype=np.uint8)
    upper = np.array([h_high, 255, 255], dtype=np.uint8)

    mask = cv2.inRange(hsv_image, lower, upper)
    result = cv2.bitwise_and(image, image, mask=mask)

    cv2.imshow("Color Detection", image)
    cv2.imshow("Sliders", result)

    if cv2.waitKey(20) & 0xFF == ord("q"):
        break

cv2.destroyAllWindows()