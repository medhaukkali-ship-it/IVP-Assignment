import cv2
import numpy as np

# Read input image
img = cv2.imread("image.jpg")

if img is None:
    print("Image not found")

else:
    # Convert to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Define 3x3 convolution kernel
    kernel = np.array([[1, 1, 1],
                       [1, -8, 1],
                       [1, 1, 1]])

    # Apply 2-D convolution
    output = cv2.filter2D(gray, -1, kernel)

    # Display images
    cv2.imshow("Original Image", gray)
    cv2.imshow("Convolved Image", output)

    cv2.waitKey(0)
    cv2.destroyAllWindows()