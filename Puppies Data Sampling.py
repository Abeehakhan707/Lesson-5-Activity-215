import numpy as np 

np.random.seed(42)

puppies = np.array([1, 0, 1, 1, 1, 1, 0, 0, 0, 0,
                    1, 1, 1, 1, 1, 1, 1, 1, 1, 1])

p = puppies.mean()

print("Mean:", p)

print("Standard deviation:", puppies.std())

print("Variance:", puppies.var())

np.random.choice(puppies, size=(1, 5), replace=True)

np.random.choice(puppies, size=(1, 5), replace=True)

print("Sample distribution with size 5")

sample_props = []

for i in range(10000):
    sample = np.random.choice(puppies, 20, replace=True)
    sample_props.append(sample.mean())

sample_props = np.array(sample_props)

print("Mean of sample proportions:", sample_props.mean())

print("Standard deviation of sample proportions:", sample_props.std())

print("Variance of sample proportions:", sample_props.var())