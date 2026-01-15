import numpy as np

my_box = np.array([1, 2, 3])
print(my_box)

my_big_box = np.array([[1, 2], [3, 4]])
print(my_big_box)

gift_box = np.array([10, 20, 30])
result = gift_box * 2
print(result) # [20, 40, 60]

zero_box = np.zeros(5)
print(zero_box) # [0. 0. 0. 0. 0.]

one_box = np.ones(5)
print(one_box) # [1. 1. 1. 1. 1.]

sequence_box = np.arange(1, 6)
print(sequence_box) # [1 2 3 4 5]