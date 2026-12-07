import numpy as np
import matplotlib.pyplot as plt

def simulate_generation(Z: int, R_0: float):
    Z_next = 0
    for i in range(Z):
        Z_next += np.random.poisson(lam=R_0)
    return Z_next

sample_a, sample_b, sample_c = [], [], []
generations = 30
lam = 1.0

Z = 10
for i in range(generations):
    sample_a.append(Z)
    Z = simulate_generation(Z=Z, R_0=lam)

Z = 10
for i in range(generations):
    sample_b.append(Z)
    Z = simulate_generation(Z=Z, R_0=lam)

Z = 10
for i in range(generations):
    sample_c.append(Z)
    Z = simulate_generation(Z=Z, R_0=lam)

plt.plot(sample_a, color="red")
plt.plot(sample_b, color="blue")
plt.plot(sample_c, color="green")

plt.show()