import numpy as np

photo = np.array([[10, 20, 30], [40, 50, 60], [70, 80, 90]])

result = photo + 30 # 모든 배열 값에 +30
print(result)
floor2 = photo[1]
print(floor2) # [40 50 60]
print(photo[1][0]) # 40