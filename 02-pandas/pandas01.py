import pandas as pd

data = {
    '이름': ['철수', '영희', '민수', '지영'],
    '나이': [25, 30, 22, 28],
    '점수': [85, 95, 70, 90]
}

df = pd.DataFrame(data)

#    이름  나이  점수
# 0  철수  25  85
# 1  영희  30  95
# 2  민수  22  70
# 3  지영  28  90
print(df)

#    이름  나이  점수
# 0  철수  25  85
# 1  영희  30  95
print(df.head(2))

# <class 'pandas.core.frame.DataFrame'>
# RangeIndex: 4 entries, 0 to 3
# Data columns (total 3 columns):
#  #   Column  Non-Null Count  Dtype
# ---  ------  --------------  -----
#  0   이름      4 non-null      object
#  1   나이      4 non-null      int64
#  2   점수      4 non-null      int64
# dtypes: int64(2), object(1)
# memory usage: 224.0+ bytes
# None
print(df.info())

#           나이         점수
# count   4.00   4.000000
# mean   26.25  85.000000
# std     3.50  10.801234
# min    22.00  70.000000
# 25%    24.25  81.250000
# 50%    26.50  87.500000
# 75%    28.50  91.250000
# max    30.00  95.000000
print(df.describe())

# (4, 3)
print(df.shape)

# 0    철수
# 1    영희
# 2    민수
# 3    지영
# Name: 이름, dtype: object
print(df['이름'])

#    이름  나이  점수
# 0  철수  25  85
# 1  영희  30  95
# 3  지영  28  90
over_25 = df[df['나이'] >= 25]
print(over_25)

# data.csv 파일을 읽어서 df라는 표로 만들어라!
# df = pd.read_csv('data.csv')