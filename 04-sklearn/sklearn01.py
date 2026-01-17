import pandas as pd
from sklearn.linear_model import LinearRegression # 머신러닝을 위한 도구

# 1. 데이터 준비 (과거 판매 기록이 포함된 데이터)
data = {
    '가격': [1000, 500, 2000, 1500, 800, 1200],
    '재고': [10, 50, 5, 20, 40, 15],
    '판매량': [30, 80, 10, 25, 60, 20] # 우리가 예측하고 싶은 '정답'
}
df = pd.DataFrame(data)

# 2. X(원인)와 y(결과) 나누기
X = df[['가격', '재고']] # 모델이 공부할 재료
y = df['판매량']        # 모델이 맞춰야 할 정답

model = LinearRegression()
model.fit(X, y) # "자, 이 데이터들 사이의 규칙을 찾아봐!" (학습 시작)

print("학습 완료!")

# 4. 새로운 과일 데이터 (가격: 1100원, 재고: 30개)
new_fruit = [[1100, 30]]

# 5. 예측하기
prediction = model.predict(new_fruit)

print(f"가격이 1100원이고 재고가 30개일 때, 예상 판매량은 약 {prediction[0]:.1f}개입니다!")