import numpy as np
import matplotlib.pyplot as plt

# 1D Cosine Signal
x = np.arange(0, 2*np.pi, 0.01)
y = np.cos(x)

plt.figure()
plt.plot(x, y)
plt.title("1D Cosine Signal")
plt.xlabel("x")
plt.ylabel("Amplitude")
plt.grid()
plt.show()


# 2D Cosine Signal
w = np.arange(0, np.pi + 0.001, np.pi/8)

x = np.arange(0, 2*np.pi, 0.1)
y = np.arange(0, 2*np.pi, 0.1)

X, Y = np.meshgrid(x, y)

for w1 in w:
    for w2 in w:
        Z = np.cos(w1*X + w2*Y)

        fig = plt.figure()
        ax = fig.add_subplot(111, projection='3d')

        ax.plot_surface(X, Y, Z, cmap='viridis')

        ax.set_title(f"2D Cosine Signal: w1={w1/np.pi:.3g}π, w2={w2/np.pi:.3g}π")
        ax.set_xlabel("x")
        ax.set_ylabel("y")
        ax.set_zlabel("Amplitude")

        plt.show()