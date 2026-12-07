# 함수생성
balance = 0 # 잔액

def deposit(amount):
    global balance
    balance += amount
    print(f"{amount}원이 입금되었습니다")

def withdraw(amount):
    global balance
    if amount > balance:
        print("잔액이 부족하여 출금할 수 없습니다")
    else:
        balance -= amount
        print(f"{amount}원이 출금되었습니다. 현재잔액: {balance}")

def check_balance(amount):
    print("현재잔액"f"{amount}원")

while True:
    select = int(input("1.입금 2.출금 3.잔액조회 4.종료"))

    if select == 1:
        amount = int(input("입금할 금액"))
        deposit(amount)

    elif select == 2:
        amount = int(input("출금할 금액"))
        withdraw(amount)

    elif select == 3:
        check_balance(balance)

    elif select == 4:
        print("시스템을 종료합니다")
        break
    else:
        print("잘못된 입력입니다")





