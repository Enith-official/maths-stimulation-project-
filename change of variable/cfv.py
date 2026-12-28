
import numpy as np
import matplotlib.pyplot as plt

# Original variable
x = np.linspace(0, 10, 100)

# Change of variable
u = 2 * x + 1

# Plot the graph
plt.figure(figsize=(8, 5))

plt.plot(x, x, label="Original Variable (x)")
plt.plot(x, u, label="New Variable (u = 2x + 1)")

plt.xlabel("Original Variable (x)")
plt.ylabel("Transformed Variable (u)")
plt.title("Simulation of Change of Variables")

plt.legend()
plt.grid(True)
plt.show()
