import cv2
import numpy as np
import os

INPUT_FOLDER = "data/page_images"
OUTPUT_FOLDER = "data/cropped_boxes"

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

for image_file in os.listdir(INPUT_FOLDER):

    if not image_file.endswith(".png"):
        continue

    image_path = os.path.join(INPUT_FOLDER, image_file)

    image = cv2.imread(image_path)

    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

    # Red color range 1
    lower_red1 = np.array([0, 100, 100])
    upper_red1 = np.array([10, 255, 255])

    # Red color range 2
    lower_red2 = np.array([160, 100, 100])
    upper_red2 = np.array([180, 255, 255])

    mask1 = cv2.inRange(hsv, lower_red1, upper_red1)
    mask2 = cv2.inRange(hsv, lower_red2, upper_red2)

    mask = mask1 + mask2

    contours, _ = cv2.findContours(
        mask,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    box_count = 0

    for contour in contours:

        x, y, w, h = cv2.boundingRect(contour)

        # Ignore tiny red objects
        if w < 50 or h < 50:
            continue

        box_count += 1

        cropped = image[y:y+h, x:x+w]

        output_path = os.path.join(
            OUTPUT_FOLDER,
            f"{os.path.splitext(image_file)[0]}_box_{box_count}.png"
        )

        cv2.imwrite(output_path, cropped)

        print("Saved:", output_path)