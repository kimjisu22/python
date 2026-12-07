#9-3
import random

def guess_number():
    number = random.randint(1, 100)
    attempts = 0

        
    
    print("1부터 100 사이의 숫자를 맞혀보세요!")
  
    
    while True:
       
            guess = int(input("숫자를 입력하세요: "))
            
            
            attempts += 1

            if guess < number:
                print(" 더 큰 숫자를 입력하세요!")
            elif guess > number:
                print(" 더 작은 숫자를 입력하세요!")
            else:
                print(f" 정답입니다! {attempts}번 만에 맞히셨습니다.")
                break
        

guess_number()
