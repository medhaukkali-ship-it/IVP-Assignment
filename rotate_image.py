import cv2


img = cv2.imread("image.jpg")

if img is None:
    print("Image not found")

else:

    cv2.imshow("Original Image", img)

  
    height, width, channels = img.shape

    print("Original Image Size:")
    print("Height:", height)
    print("Width:", width)
    print("Channels:", channels)

    rotated = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)

    cv2.imshow("Rotated Image", rotated)


    print("Rotated Image Size:")
    print("Height:", rotated.shape[0])
    print("Width:", rotated.shape[1])


    cv2.waitKey(0)

    
    cv2.destroyAllWindows()