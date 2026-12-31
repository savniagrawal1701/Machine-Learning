import random
import matplotlib.pyplot as plt
import numpy as np
# Function to simulate a coin toss
def flip_coin():
    return random.choice(['H', 'T'])
# Simulate flipping a coin multiple times
def simulate_coin_tosses(n):
    results = [flip_coin() for _ in range(n)]
    return results
# Calculate the probability of getting heads
def probability_of_heads(results):
    heads_count = results.count('H')
    return heads_count / len(results)
# Simulate 1000 coin tosses
n_tosses = 10
results = simulate_coin_tosses(n_tosses)
print(results)
prob_heads = probability_of_heads(results)
print(prob_heads)
print(f'Out of {n_tosses} tosses, the probability of heads is approximately {prob_heads:.2f}')


