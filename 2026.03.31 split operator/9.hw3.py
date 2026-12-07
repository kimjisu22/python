import random
num = random.randint(1,100)

def max():
    print("더 큰 숫자를 맞춰보세요")

def min():
    print("더 작은 숫자를 맞춰보세요")

i = 1
n = 0
while n != num:
    n = int(input("값을 넣으세요"))
    if n > num:
        print("더 작은 숫자")
        i+=1
        continue
    elif n < num:
        print("더 큰 숫자")
        i+=1
        continue
    else:
        print(f"정답{i}")
        break


