import yfinance as yf
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import MinMaxScaler
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense, Dropout
from tensorflow.keras.callbacks import EarlyStopping

# 1. 데이터 불러오기 (Close와 Volume 두 가지 피처 사용)
df = yf.download('005930.KS', start='2020-01-01', end='2026-01-14', auto_adjust=True)

# 2. 데이터 전처리
# 피처 데이터(X용): 종가와 거래량
data_x = df[['Close', 'Volume']].values
# 타겟 데이터(y용): 종가
data_y = df[['Close']].values

# 스케일러 분리 (역스케일링을 편하게 하기 위함)
scaler_x = MinMaxScaler(feature_range=(0, 1))
scaler_y = MinMaxScaler(feature_range=(0, 1))

scaled_x = scaler_x.fit_transform(data_x)
scaled_y = scaler_y.fit_transform(data_y)

# 3. 데이터셋 생성 (Window Size = 60일)
window_size = 60
X, y = [], []

for i in range(window_size, len(scaled_x)):
    # i-60부터 i-1까지의 [종가, 거래량] 묶음
    X.append(scaled_x[i-window_size:i])
    # i번째 날의 종가
    y.append(scaled_y[i, 0])

X, y = np.array(X), np.array(y)

# 4. 데이터 분할
train_size = int(len(X) * 0.8)
X_train, X_test = X[:train_size], X[train_size:]
y_train, y_test = y[:train_size], y[train_size:]

print(f"입력 데이터 형태: {X_train.shape}") # (샘플수, 60, 2) 확인

# 5. LSTM 모델 설계
model = Sequential([
    # input_shape의 마지막 차원이 1에서 2로 변경되었습니다.
    LSTM(units=50, return_sequences=True, input_shape=(X_train.shape[1], 2)),
    Dropout(0.2),
    LSTM(units=50, return_sequences=False),
    Dropout(0.2),
    Dense(units=1)
])

model.compile(optimizer='adam', loss='mean_squared_error')
early_stop = EarlyStopping(monitor='val_loss', patience=5, restore_best_weights=True)

# 6. 모델 학습
model.fit(X_train, y_train, epochs=100, batch_size=32, validation_split=0.2, callbacks=[early_stop], verbose=1)

# 7. 예측 및 역스케일링
predictions = model.predict(X_test)
# 예측값은 종가이므로 scaler_y로 역스케일링
predictions = scaler_y.inverse_transform(predictions)
y_test_actual = scaler_y.inverse_transform(y_test.reshape(-1, 1))

# 8. 결과 시각화
plt.figure(figsize=(14, 5))
plt.plot(y_test_actual, color='blue', label='Actual Samsung Price')
plt.plot(predictions, color='red', label='Predicted Samsung Price')
plt.title('Samsung Electronics Price Prediction (with Volume)')
plt.xlabel('Time')
plt.ylabel('Stock Price (KRW)')
plt.legend()
plt.show()