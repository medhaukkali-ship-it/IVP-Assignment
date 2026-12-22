import cv2
import numpy as np

# Read image
img = cv2.imread("image.jpg")

if img is None:
    print("Image not found")

else:
    # Separate B, G and R channels
    B, G, R = cv2.split(img)

    # Create colour images
    red = cv2.merge([B*0, G*0, R])
    green = cv2.merge([B*0, G, R*0])
    blue = cv2.merge([B, G*0, R*0])

    # Get image dimensions
    h, w = img.shape[:2]

    # Create blank output image
    output = np.zeros_like(img)

    # Place images in four quadrants
    output[:h//2, :w//2] = red[:h//2, :w//2]
    output[:h//2, w//2:] = green[:h//2, w//2:]
    output[h//2:, :w//2] = blue[h//2:, :w//2]
    output[h//2:, w//2:] = img[h//2:, w//2:]

    # Display output
    cv2.imshow("Four Quadrant Image", output)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    # Display result
    cv2.imshow("Four Quadrant Image", output)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
