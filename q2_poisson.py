import math
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import poisson

lam = 3   # average calls per minute
k = 2     # exactly 2 calls

print("\n--------------------------------")
print("Student Name: Sonanzat Horam")
print("This is my second practical program")


manual = math.exp(-lam) * (lam ** k) / math.factorial(k)

scipy_val = poisson.pmf(k, lam)

print(f"Manual  P(X = {k}) = {manual:.4f}")
print(f"Scipy   P(X = {k}) = {scipy_val:.4f}")
print(f"Probability in percent = {scipy_val * 100:.2f}%")

x = np.arange(0, 11)
pmf = poisson.pmf(x, lam)
colors = ["tomato" if i == k else "skyblue" for i in x]
plt.bar(x, pmf, color=colors, edgecolor="black")
plt.title("Poisson Distribution (lambda = 3 calls/min)\n Prepared By:Sonanzat Horam" )

plt.xlabel("Number of calls per minute")
plt.ylabel("Probability")
plt.xticks(x)
plt.show()