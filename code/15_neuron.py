import numpy as np

x = np.array([2.0, 1.0, 3.0])        # đầu vào
w = np.array([0.5, -1.0, 0.2])       # trọng số
b = 0.3                              # độ lệch

z = np.dot(w, x) + b                 # tổng có trọng số
relu = max(0.0, z)                   # hàm kích hoạt ReLU
sigmoid = 1 / (1 + np.exp(-z))       # hàm kích hoạt sigmoid
print(round(z, 2), round(relu, 2), round(sigmoid, 3))
