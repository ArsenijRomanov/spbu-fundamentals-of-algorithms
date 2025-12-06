import matplotlib.pyplot as plt
import numpy as np
import matplotlib
matplotlib.use("TkAgg")

x = np.linspace(-2., 2., 128, endpoint=True)
y1 = x**2
y2 = np.exp(x)

# 1 график
# fig, ax = plt.subplots(1, 1, figsize=(6, 4))  # nrows=1, ncols=1
# ax.plot(x, y1, linewidth=2)  # linewidth задает толщину линии
# ax.plot(x, y2, "--", linewidth=2)  # "--" является позиционным аргументом, задающим цвет и стиль линии
# ax.set_xlabel(r'$x \in \mathbb{R}$', fontsize=12)
# ax.set_ylabel(r'$y(x)$', fontsize=12)
# ax.grid()
# fig.tight_layout()  # убирает ненужные паддинги по границам
# plt.show()

# 2 графика
# fig, axes = plt.subplots(1, 2, figsize=(8, 4))
# axes[0].plot(x, y1, "r")  # в этот раз мы используем fmt для задания цвета
# axes[1].plot(x, y2, "b")
# for ax in axes:
#     ax.set_xlabel(r'$x$', fontsize=12)
#     ax.set_ylabel(r'$y(x)$', fontsize=12)
#     ax.grid()
# fig.tight_layout()
# plt.show()


m = np.random.rand(16, 16)

fig, ax = plt.subplots(1, 1, figsize=(4, 4))
ax.imshow(m)
fig.tight_layout()
plt.show()
















