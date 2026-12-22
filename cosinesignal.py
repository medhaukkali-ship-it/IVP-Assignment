import numpy as np
import matplotlib.pyplot as plt

# 1-D Cosine Signal
x = np.arange(0, 2*np.pi, 0.1)
y = np.cos(x)

plt.figure()
plt.plot(x, y)
plt.title("1-D Cosine Signal")
plt.xlabel("x")
plt.ylabel("Amplitude")
plt.grid()

# 2-D Cosine Signals
x = np.arange(0, 2*np.pi, 0.1)
y = np.arange(0, 2*np.pi, 0.1)

X, Y = np.meshgrid(x, y)

for w1 in np.arange(0, np.pi + 0.001, np.pi/8):
    for w2 in np.arange(0, np.pi + 0.001, np.pi/8):

        Z = np.cos(w1*X + w2*Y)

        plt.figure()
        plt.imshow(Z, cmap="gray")
        plt.title("2-D Cosine: w1=" + str(round(w1, 2)) +
                  ", w2=" + str(round(w2, 2)))
        plt.axis("off")

plt.show()