#9-2
balance = 0  # 초기 잔액

def deposit(amount):
    global balance
    balance += amount
    print(f"💰 {amount}원이 입금되었습니다. 현재 잔액: {balance}원")

def withdraw(amount):
    global balance
    if amount > balance:
        print(f" 출금 실패! 잔액이 부족합니다. 현재 잔액: {balance}원")
    else:
        balance -= amount
        print(f"{amount}원이 출금되었습니다. 현재 잔액: {balance}원")

def check_balance():
    print(f" 현재 잔액: {balance}원")

while True:
    print("\n[ 은행 계좌 시스템 ]")
    print("1. 입금  2. 출금  3. 잔액 조회  4. 종료")
    choice = input("선택: ")

    if choice == "1":
        amount = int(input("입금할 금액: "))
        deposit(amount)
    elif choice == "2":
        amount = int(input("출금할 금액: "))
        withdraw(amount)
    elif choice == "3":
        check_balance()
    elif choice == "4":
        print(" 시스템을 종료합니다.")
        break
    else:
        print("잘못된 입력입니다.")
