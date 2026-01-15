import numpy as np

train = np.array([10, 20, 30, 40])
print(len(train))  # 결과: 4

building = np.array([[1, 2], [3, 4], [5, 6]])
print(len(building))  # 결과: 3
print(building.size)  # 결과: 6
print(building.shape) # 결과: (3, 2)