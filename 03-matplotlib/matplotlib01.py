import matplotlib.pyplot as plt
import pandas as pd

# Mac에서 한글 깨짐을 방지하는 설정
plt.rc('font', family='AppleGothic')
# 마이너스 기호(-)가 깨지는 현상 방지
plt.rcParams['axes.unicode_minus'] = False

fruit_store = pd.DataFrame({
    '상품': ['사과', '바나나', '딸기', '포도'],
    '가격': [1000, 500, 2000, 1500],
    '재고': [10, 50, 5, 20]
})

# 1. 캔버스 만들기 (가로 8, 세로 5 크기)
plt.figure(figsize=(8, 5))

# 2. 막대그래프 그리기 (X축은 상품명, Y축은 가격)
plt.bar(fruit_store['상품'], fruit_store['가격'], color='skyblue')

# 3. 꾸미기
plt.title('과일별 가격 현황') # 제목
plt.xlabel('과일 이름')      # X축 이름
plt.ylabel('가격 (원)')      # Y축 이름

# 4. 화면에 보여줘!
# plt.show()

# plt.figure()	            도화지 준비	어떤 크기의 종이에 그릴지 결정
# plt.bar()	                막대 그리기	실제로 데이터를 막대로 표현 (가로줄, 세로줄 지정)
# plt.title() / xlabel()	이름표 붙이기	이 그림이 무엇인지 설명 추가
# plt.show()	            완성작 전시	코드로만 존재하던 그림을 화면에 출력

# 화면을 1행 2열로 나누고 첫 번째 칸 선택
plt.subplot(1, 2, 1)
plt.bar(fruit_store['상품'], fruit_store['가격'], color='orange')
plt.title('과일 가격')

# 두 번째 칸 선택
plt.subplot(1, 2, 2)
plt.bar(fruit_store['상품'], fruit_store['재고'], color='green')
plt.title('과일 재고')

plt.tight_layout() # 그래프끼리 겹치지 않게 간격 조절
plt.show()