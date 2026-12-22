
import cv2
import numpy as np

# Read image in grayscale
img = cv2.imread("image.jpg", 0)

if img is None:
    print("Image not found")
else:
    # Apply Fourier Transform
    dft = np.fft.fft2(img)

    # Move low frequencies to centre
    dft_shift = np.fft.fftshift(dft)

    # Create filter mask
    rows, cols = img.shape
    mask = np.zeros((rows, cols), np.uint8)

    center_row = rows // 2
    center_col = cols // 2
    radius = 30

    cv2.circle(mask, (center_col, center_row), radius, 1, -1)

    # Low-pass filtering
    low = dft_shift * mask

    # High-pass filtering
    high = dft_shift * (1 - mask)

    # Inverse Fourier Transform
    low_img = np.abs(np.fft.ifft2(np.fft.ifftshift(low)))
    high_img = np.abs(np.fft.ifft2(np.fft.ifftshift(high)))

    # Display results
    cv2.imshow("Original", img)
    cv2.imshow("Low Pass Filter", np.uint8(np.clip(low_img, 0, 255)))
    cv2.imshow("High Pass Filter", np.uint8(np.clip(high_img, 0, 255)))

    cv2.waitKey(0)
    cv2.destroyAllWindows()
