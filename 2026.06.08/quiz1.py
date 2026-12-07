# 자료구조 5장 검색
# 퀴즈
numList=[4,7,1,9,3,6,2]
print("=== 선형 검색 프로그램 ===")
num = input("찾을 숫자를 입력하세요(종료: exit): ")
k = 0
for i in range(len(numList)):
    if num != numList[i]:
        print("찾을 수 없습니다.")
    i=i+1
    if num == numList[i]:
        print(f"{num}은 {numList[i]}번째 위치에 있습니다.")
    break







