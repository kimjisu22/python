# add()함수를 이용한 정수의 덧셈과 결과 반환
# def add(x,y):
#     return x + y
#
# print("100과 200의 합: ", add(100,200))

# 람다 함수를 정의하고 add라는 변수를 통해 참조하기
# add = lambda x, y: x+y
# print("100과 200의 합: ", add(100,200))
#
# # 인라인 람다 함수와 인자를 이용한 덧셈
# print("100rhk 200dml 합: ",(lambda x, y: x + y)(100,200))

# 퀴즈

# def add(a,b):s

# 필터함수
# # 19세 이상의 값이 들어오면 True, 그렇지 않으면 False를 반환
# def adult_func(n):
#     if n >= 19:
#         return True
#     else:
#         return False
# ages = [34, 39, 20, 18, 13, 54]
# print("성년 리스트: ")
# for a in filter(adult_func, ages):
#     print(a, end='')

# 필터를 람다로 바꾸기
# ages = [34, 39, 20, 18, 13, 54]
# print("성년 리스트: ")
# for a in filter(lambda x: x>19, ages):
#     print(a, end='')

# 람다 함수를 이용한 음수값 추출기능(필터함수를 람다로 바꿔서 하기)
# n_list = [-30, 45, -5, -90, 20, 53, 77, -36]
# minus_list = []
# for n in filter(lambda x: x < 0, n_list):
#     minus_list.append(n)
# print("음수 리스트: ", minus_list)

# 람다 함수를 이용한 음수 값 추출기능 2
# n_list = [-30, 45, -5, 90, 20, 53, 77, -36]
# minus_list=[]
# for n in filter(lambda x: x < 0, n_list):

# 람다 함수를 이용한 음수 값 추출기능 3
# 짝수만 걸러내기
# 문자열에서 빈 문자열 제거

# 퀴즈 1.
# 2)
# n_list=[1,2,3,4,5,6,7,8,9,10]
#
# # 맵 함수
# a = [1,2,3,4,5,6,7]
# square_a = list(map(lambda x: x**2,a))
# print(square_a)
#
# # list없이 map만 하면 주소값이 나옴
# a = [1,2,3,4,5,6,7]
# square_a = map(lambda x: x**2,a)
# print(square_a)

# 리스트 축약 기본문법
# map과 유사하다
# squares = [x**2 for x in range(1,6)]
# print(squares)

#리스트 축약 조건이 있는 문법
# filter함수랑 유사하다?
# result = [x**2 for x in range(1,6) if x % 2 == 0]
# print(result)

# 리스트 축약 - 맵과 람다 함수를 이용한 리스트의 제곱 구하기
# a = [1,2,3,4,5,6,7]
# a = list(map(lambda x: x**2, a))
# print(a)

# 리스트 축약 표현식을 이용한 리스트의 제곱 구하기
# a = [1,2,3,4,5,6,7]
# a = [x**2 for x in a]
# print(a)

# 리스트 축약 표현식과 range를 이용한 리스트의 제곱 구하기
# a = [x**2 for x in range(1,8)]
# print(a)

# if 조건식을 이용한 리스트 축약
# list()함수, filter()함수, 람다 함수를 이용한 필터링
# ages = [34, 39, 20, 18, 13, 54]
# adult_ages = list(filter(lambda x: x>=19, ages))
# print("성년 리스트: ", adult_ages)

# 리스트 축약 표현을 이용한 필터링
# ages = [34, 39, 20, 18, 13, 54]
# print("성년 리스트: ", [x for x in ages if x >=19])

# list()함수, filter()함수, 람다 함수를 이용한 필터링
# n_list = [-30, 45, -5, -90, 20, 53, 77, -36]
# minus_list = list(filter(lambda x: x<0, n_list))
# print("음수 리스트: ", minus_list)

# 리스트 축약 표현과 if조건식을 이용한 필터링
# n_list=[-30, 45, -5, -90, 20, 53, 77, -36]
# minus_list = [x for x in n_list if x < 0]
# print("음수 리스트: ", minus_list)

# 리스트 축약 표현과 if 조건식을 이용한 필터링 p.29
# 빈 공백("")을 삭제 후 출력하시오.
# words = ["apple","", "banana","","cherry"]
# cleans=[x for x in words if x!=""]
# print(f"{words}={cleans}")

# 리스트 축약 표현과 if조건식을 이용한 필터링
# n_list = [-30, 45, -5, -90, 20, 53, 77, -36]
# minus_list = [x for x in n_list if x < 0]
# print("음수 리스트: ", minus_list)

# 0에서 9까지 숫자를 포함하는 리스트
# a = [x for x in range(0,10)]
# print(a)
# 0에서 9까지 숫자의 제곱 값
# a = [x**2 for x in range(10)]
# print(a)
# 0에서 9까지 숫자 중 짝수 값
# a = [x for x in range(10) if x % 2 == 0]
# print(a)
# 0에서 9까지 숫자 중 홀수 값
# a = [x for x in range(10) if x % 2 == 1]
# print(a)
# 0에서 9까지 숫자 중 짝수의 제곱 값
# a = [x**2 for x in range(10) if x % 2 == 0]
# print(a)
# 0에서 9까지 숫자 중 홀수의 제곱 값
# a = [x**2 for x in range(10) if x % 2 == 1]
# print(a)

# 정리
# 람다함수를 이용한 덧셈
# add = lambda x, y:x+y
# print("100과 200의 합: ", add(100,200))

# 퀴즈
# 일반함수와 람다함수를 정의와 호출
# 일반함수
def sub(x,y):
   return x - y
print(sub(200,100))

# 람다함수
sub = lambda x,y: x-y
print(sub(200,100))

# 인라인 람다함수
print('200과 100의 차:', (lambda x,y: x-y)(200,100))

# 퀴즈 - 람다함수의 응용
# 1)
# even_list = []
# list =