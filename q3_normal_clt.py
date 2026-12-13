import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm

np.random.seed(42)


# ---- Part A: normal data and its PDF ----
mu, sigma = 50, 10
data = np.random.normal(mu, sigma, 1000)
print("\n--------------------------------")
print("Student Name: Sonanzat Horam")
print("This is my third practical program")


x = np.linspace(mu - 4 * sigma, mu + 4 * sigma, 500)
pdf = norm.pdf(x, mu, sigma)

print("Sample mean :", round(data.mean(), 3))
print("Sample std  :", round(data.std(ddof=1), 3))

plt.figure(figsize=(7, 4))
plt.hist(data, bins=30, density=True, alpha=0.6, color="skyblue", edgecolor="black", label="Random data")
plt.plot(x, pdf, "r-", linewidth=2, label="Normal PDF")
plt.title("Normal Distribution (mean=50, sd=10)\n Prepared by:Sonanzat Horam")
plt.xlabel("Value")
plt.ylabel("Density")
plt.legend()
plt.show()

# ---- Part B: Central Limit Theorem ----
# Take a clearly NON-normal population (exponential) and use sample means
population = np.random.exponential(scale=2.0, size=100000)
sample_size = 40
num_samples = 2000
sample_means = [np.mean(np.random.choice(population, sample_size)) for _ in range(num_samples)]

pop_mean, pop_std = population.mean(), population.std()
theo_se = pop_std / np.sqrt(sample_size)
print("\nPopulation mean          :", round(pop_mean, 3))
print("Mean of sample means     :", round(np.mean(sample_means), 3))
print("Std of sample means      :", round(np.std(sample_means), 3))
print("Theoretical sigma/sqrt(n):", round(theo_se, 3))

fig, ax = plt.subplots(1, 2, figsize=(12, 4))
ax[0].hist(population, bins=50, color="orange", edgecolor="black")
ax[0].set_title("Population (Exponential - not normal)")

ax[1].hist(sample_means, bins=40, density=True, color="lightgreen", edgecolor="black", label="Sample means")
xs = np.linspace(min(sample_means), max(sample_means), 300)
ax[1].plot(xs, norm.pdf(xs, pop_mean, theo_se), "r-", linewidth=2, label="Normal curve")
ax[1].set_title(f"Distribution of sample means (n={sample_size})")
ax[1].legend()
plt.tight_layout()
plt.show()