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
    print("현재잔액"f"{balance}원")


