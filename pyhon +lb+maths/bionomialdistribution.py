import numpy as np
from scipy.stats import binom
import matplotlib.pyplot as plt

# Define parameters for a binomial distribution (e.g., 10 coin flips, probability of heads = 0.5)
n= int(input("Enter number of independant trials"))  # Number of trials
p = 0.5 # Probability of success

# Number of successes to check
k = n= int(input("Enter number of getting k success")) 
probability_exactly_k = binom.pmf(k, n, p)
print(f"Probability of exactly {k} heads: {probability_exactly_k}") 
# Output will be approximately 0.1171875
# Create an array of all possible number of successes (0 to n)
x = np.arange(0, n + 1)

# Calculate PMF for each possible outcome
pmf_values = binom.pmf(x, n, p)

# Plot the distribution
plt.bar(x, pmf_values)
plt.xlabel("Number of Successes")
plt.ylabel("Probability")
plt.title(f"Binomial Distribution (n={n}, p={p})")
plt.show()
