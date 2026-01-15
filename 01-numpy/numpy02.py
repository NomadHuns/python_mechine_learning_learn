import numpy as np

my_box = np.array([120, 85, 150, 200, 60, 90, 180])
sum_result = np.sum(my_box) # 배열 값 다 더하기
print(sum_result);

mean_result = np.mean(my_box) # 배열 값 평균
print(mean_result)

hundred_result = my_box[my_box > 100] # 100보다 큰 값만 배열로 구성
print(hundred_result)
print(len(hundred_result)) # 배열 길이 구하기
