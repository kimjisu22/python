##text = "안녕하세요 여러분"
##result = text.split()
##print(result)

##text = "apple, banana, grape"
##result = text.split(",")
##print(result)

##text = "사과, 바나나 포도 오렌지"
##result = text.split(",", 2)
##print(result)

##text = "2026-03-29: 서버 오류가 발생했습니다"
##result = text.split(":", 1)
##print(result)

##text = "eslee@kopo.ac.kr"
##result = text.split("@",1)
##print(result)

text = "5 + 3"
fomular = text.split()
print(fomular)

## 원래 이렇게 쓰는건데
num1 = fomular[0]
operator = fomular[1]
num2 = fomular[2]

## 이렇게 간단하게 써도 된다
num1,operator, num2 = text.split()

print(f"첫 번째 숫자: {num1}")
print(f"연산자: {operator}")
print(f"두 번째 숫자: {num2}")
