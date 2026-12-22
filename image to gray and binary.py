import cv2

# Read the input image
img = cv2.imread("image.jpg")

if img is None:
    print("Image not found")

else:
    # Convert colour image into grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Convert grayscale image into binary image
    _, binary = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)

    # Display all three images
    cv2.imshow("Original Image", img)
    cv2.imshow("Grayscale Image", gray)
    cv2.imshow("Binary Image", binary)

    cv2.waitKey(0)
    cv2.destroyAllWindows()