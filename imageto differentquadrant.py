import cv2
import numpy as np

# Read the original image
img = cv2.imread("image.jpg")

if img is None:
    print("Image not found")

else:
    h, w = img.shape[:2]

    # Split image into B, G, R channels
    B, G, R = cv2.split(img)

    # Create black images
    red = np.zeros_like(img)
    green = np.zeros_like(img)
    blue = np.zeros_like(img)

    # Keep only the required channel
    red[:, :, 2] = R
    green[:, :, 1] = G
    blue[:, :, 0] = B

    # Create output image
    output = np.zeros_like(img)

    # Divide into four quadrants
    output[:h//2, :w//2] = red[:h//2, :w//2]
    output[:h//2, w//2:] = green[:h//2, w//2:]
    output[h//2:, :w//2] = blue[h//2:, :w//2]
    output[h//2:, w//2:] = img[h//2:, w//2:]

    # Display result
    cv2.imshow("Four Quadrant Image", output)

    cv2.waitKey(0)
    cv2.destroyAllWindows()