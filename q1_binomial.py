import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import binom

n = 10      # number of trials
p = 0.5     # probability of success

x = np.arange(0, n + 1)
pmf = binom.pmf(x, n, p)

# Mean and variance
mean = n * p
variance = n * p * (1 - p)

print("\n--------------------------------")
print("Student Name: Sonanzat Horam")
print("This is my first practical program")
print("Binomial Distribution (n = %d, p = %.2f)" % (n, p))
print("--------------------------------")

for k, pr in zip(x, pmf):
    print(f"P(X = {k:2d}) = {pr:.4f}")

print("--------------------------------")
print("Mean (n*p)         :", mean)
print("Variance (n*p*q)   :", variance)
print("Std. deviation     :", round(np.sqrt(variance), 4))

plt.bar(x, pmf, color="skyblue", edgecolor="black")
plt.axvline(mean, color="red", linestyle="--", label=f"Mean = {mean}")

plt.title(f"Binomial Distribution (n={n}, p={p})")
plt.xlabel("Number of Successes (X)")
plt.ylabel("P(X = k)")

# Add your name inside the graph
plt.figtext(0.99, 0.01, "Prepared by: Sonanzat Horam",
            ha="right", fontsize=9)

plt.legend()
plt.show()