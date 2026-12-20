import numpy as np

a = np.random.randint(1, 100, (30, 4))

print("Matrix:\n", a)
print("Shape:", a.shape)
print("Total:", np.sum(a))
print("Mean:", np.mean(a))
print("Maximum:", np.max(a))
print("Minimum:", np.min(a))
print("Column average:", np.mean(a, axis=0))
print("Row average:", np.mean(a, axis=1))

print("First 5 rows:\n", a[:5])
print("Values above 90:", a[a > 90])

print("After adding 10:\n", a + 10)