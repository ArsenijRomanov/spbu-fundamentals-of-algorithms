from random import sample
import numpy as np

a = np.ones((5, 5))
a[1:-1, 1:-1] = 0

print(a)
print()

b = np.zeros((5, 5))
b[0, 0:] = 1
b[(0, -1), 0:] = 1
b[0:, (0, -1)] = 1

print(b)
print()

c = np.zeros((8, 8))
c[0::2, 0::2] = 1
c[1::2, 1::2] = 1

print(c)
print()

d = np.array(np.arange(1, 10, 1), dtype=np.int16)
d = d.reshape((3, 3))
d = d.T
d = d[:, ::-1]

print(d)
print()

stock_prices = np.array([100, 102, 101, 105, 107, 110, 108, 109, 112, 115, 114, 116, 118, 120, 119])

week_avg = np.zeros(len(stock_prices) - 6)
for i in range(0, len(week_avg)):
    week_avg[i] = stock_prices[i:(i + 7)].mean()

print(week_avg)
print()

# ex 7
salaries = np.array([58000, 60000, 62000, 20000, 1000000, 52000, 54000, 68000, 70000, 56000, 64000])
q1 = np.percentile(salaries, 25)
q3 = np.percentile(salaries, 75)
iqr = q3 - q1
print(q1, q3, iqr)

sample = salaries[(salaries >= q1 - 1.5 * iqr) & (salaries <= q3 + 1.5 * iqr)]

print(sample, sample.mean())
print()

# ex 8
print("ex 8\n")

def r(x, y):
    return (x**2 + y**2)**0.5

coordinates = np.random.uniform(-1_000_000, 1_000_000, (10, 2))

radii = r(coordinates[:, 0], coordinates[:, 1])
angles = np.arctan2(coordinates[:, 1], coordinates[:, 0])
radii = radii.reshape(-1, 1)
angles = angles.reshape(-1, 1)

new_coordinates = np.concatenate([radii, angles], axis=1)

print(new_coordinates)
print()

# ex 9
print("ex 9")

v1 = np.array([1, 2, 3], dtype=np.float64)
v2 = np.array([4, 5, 6], dtype=np.float64)
b = np.array([1, 0, 0], dtype=np.float64)

V = np.column_stack((v1, v2))
P = V @ np.linalg.inv(V.T @ V) @ V.T
b_proj = P @ b

print(b_proj)
print()

# ex 10
print("ex 10")

v = np.array([4.3, 1.0, 3.9, 5.0, 2.0, 1.9])
n = 4
idx = np.argmin(np.abs(v - n))
result = v[idx]

print(result)
print()































































