import bank_module as bank

while True:
    select = int(input("1.입금 2.출금 3.잔액조회 4.종료"))

    if select == 1:
        amount = int(input("입금할 금액"))
        bank.deposit(amount)

    elif select == 2:
        amount = int(input("출금할 금액"))
        bank.withdraw(amount)

    elif select == 3:
        bank.check_balance()

    elif select == 4:
        print("시스템을 종료합니다")
        break
    else:
        print("잘못된 입력입니다")

addMoney = bank.deposit(amount)
outputMoney = bank.withdraw(amount)
checkMoney = bank.check_balance()

bank.deposit(addMoney)
bank.withdraw(outputMoney)
bank.check_balance(checkMoney)





