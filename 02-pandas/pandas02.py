import pandas as pd

# 과일 가게 데이터
fruit_store = pd.DataFrame({
    '상품': ['사과', '바나나', '딸기', '포도'],
    '가격': [1000, 500, 2000, 1500],
    '재고': [10, 50, 5, 20]
})

# 여기에 가격의 평균을 구하는 코드를 작성해보세요!
average = fruit_store['가격'].mean()
sum_result = fruit_store['재고'].sum()
max_price = fruit_store['가격'].max()
min_price = fruit_store['가격'].min()
count_fruit = fruit_store['상품'].count()
spread = fruit_store.std(numeric_only=True)
print(average) # 결과: 1250.0
print(sum_result) # 결과: 85
print(max_price) # 결과: 2000
print(min_price) # 결과: 500
print(count_fruit) # 4
# 가격    645.497224
# 재고     20.155644
# dtype: float64
print(spread)

# 1. 재고가 10개보다 많은 데이터만 필터링
many_stock = fruit_store[fruit_store['재고'] > 10]

# 2. 그 데이터들의 가격 평균 구하기
avg_many_stock = many_stock['가격'].mean()
print(avg_many_stock) # 1000