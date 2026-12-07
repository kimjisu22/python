inputData = 0

##함수 생성
def add(num1,num2):
    result = int(num1) + int(num2)
    print(result)


def minus(num1,num2):
   result2 = int(num1) - int(num2)
   print(result2)

def mul(num1,num2):
   result3 = int(num1) * int(num2)
   print(result3)

def div(num1,num2):
   result4 = int(num1) / int(num2)
   print(result4)
    
##입출력
while True:
    inputData = input("원하는 계산식을 입력하세요(예:5 + 3)")

     
    if inputData == 'exit':
        print("계산기를 종료합니다")
        break
    num1,operator,num2 = inputData.split()

    if operator == '+':
       add(num1,num2)

    elif operator == '-':
       minus(num1,num2)

    elif operator == '*':
       mul(num1, num2)

    elif operator == '/':
        div(num1, num2)
    else:
        print("계산식을 다시 입력해주세요")







