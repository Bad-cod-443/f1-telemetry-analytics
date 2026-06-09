import matplotlib.pyplot as plt
import numpy as np

# Базовый линейный график
x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]
plt.plot(x, y)
plt.show()

# Несколько линий
plt.plot(x, y, label='Линия 1')
plt.plot(x, [1, 3, 5, 7, 9], label='Линия 2')
plt.legend()

# Стили линий и цвета
plt.plot(x, y, 'r--', linewidth=2, marker='o')
