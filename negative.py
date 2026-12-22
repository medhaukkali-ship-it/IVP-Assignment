import cv2

# Read the input image
img = cv2.imread("image.jpg")

if img is None:
    print("Image not found")

else:
    # Generate negative image
    negative = 255 - img

    # Display images
    cv2.imshow("Original Image", img)
    cv2.imshow("Negative Image", negative)

    cv2.waitKey(0)
    cv2.destroyAllWindows()