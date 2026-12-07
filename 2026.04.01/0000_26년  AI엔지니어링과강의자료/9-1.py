def add(a,b):
    return a+b


def subtract(a,b):
    return a-b


def mul(a,b):
    return a*b

def div(a,b):
    if b== 0 :
        return "0으로 나눌수 없습니다."
    return a/b

while True:
    user_input=input("원하는 계산식을 입력하세요.(예 5 + 3) ")
    if user_input.lower() =="exit":
       print("계산기를 종료합니다. ")
       break

    num1, op, num2=user_input.split()
    aaa = user_input.split()
   
    num1,num2 =int(num1),int(num2)


    if op == '+':
        print(f'결과 :  {add(num1,num2)}')
        
    elif op == '-':
        print(f'결과 : {subtract(num1,num2)}')    

    elif op == '*':
        print(f'결과 : {mul(num1,num2)}')

    elif op == '/':
        print(f'결과 : {div(num1,num2)}')
      
    else:
        print("잘못된 연산입니다.")
   

    
