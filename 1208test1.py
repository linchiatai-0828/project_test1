import numpy as np

a = np.array(["A", "B", "C"])

b = np.array([10, 20, 30])

c = np.argmax(b) #2

d = np.argmin(b) #0

print("最大的品項:",a[c])

print("最小的品項:",a[d])
