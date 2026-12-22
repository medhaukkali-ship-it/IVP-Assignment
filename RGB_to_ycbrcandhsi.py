
import cv2
import numpy as np

img = cv2.imread("image.jpg")

if img is None:
    print("Image not found")

else:
    # RGB to YCbCr
    ycrcb = cv2.cvtColor(img, cv2.COLOR_BGR2YCrCb)
    Y, Cr, Cb = cv2.split(ycrcb)

    # RGB to HSI
    rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    rgb = rgb / 255.0

    R = rgb[:, :, 0]
    G = rgb[:, :, 1]
    B = rgb[:, :, 2]

    I = (R + G + B) / 3

    S = 1 - (3 * np.minimum(np.minimum(R, G), B) /
             (R + G + B + 0.000001))

    num = 0.5 * ((R - G) + (R - B))
    den = np.sqrt((R - G)**2 + (R - B)*(G - B))

    theta = np.arccos(np.clip(num / (den + 0.000001), -1, 1))

    H = np.where(B <= G, theta, 2*np.pi - theta)
    H = H / (2*np.pi)

    H = np.uint8(H * 255)
    S = np.uint8(S * 255)
    I = np.uint8(I * 255)

    # Display YCbCr components
    cv2.imshow("Original Image", img)
    cv2.imshow("Y Component", Y)
    cv2.imshow("Cb Component", Cb)
    cv2.imshow("Cr Component", Cr)

    # Display HSI components
    cv2.imshow("Hue", H)
    cv2.imshow("Saturation", S)
    cv2.imshow("Intensity", I)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
