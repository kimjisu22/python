# 2.
class BankAccount:
    def __init__(self,account_number,customer_name, balance=0):
        self.account_number = account_number
        self.customer_name = customer_name
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"{amount}원이 입금완료! 현재잔액: {self.balance}원")

    def withdraw(self, amount):
        if amount > self.balance:
            print("잔액이 부족하여 출금할 수 없습니다")
        else:
            self.balance -= amount
            print(f"{amount}원이 출금완료! 현재잔액: {self.balance}원")

    def check_balance(self):
        print("현재 잔고: "f"{self.balance}원")

    def account_info(self):
        print(f"계좌번호: {self.account_number}")
        print(f"고객이름: {self.customer_name}")
        print(f"잔고: {self.balance}")

my_bankAccount = BankAccount("123-456","홍길동",10000)
my_bankAccount.deposit(5000)
# my_bankAccount.account_info()
my_bankAccount.withdraw(3000)
my_bankAccount.check_balance()

