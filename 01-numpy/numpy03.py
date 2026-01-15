import numpy as np

scores = np.array([50, 80, 95, 100, 30])
print(scores)

max_score = np.max(scores) # 배열의 최대값
min_score = np.min(scores) # 배열의 최솟값
print(max_score)
print(min_score)

normalized_scores = (scores - min_score) / (max_score - min_score) # Min-Max Scaling
print(normalized_scores)