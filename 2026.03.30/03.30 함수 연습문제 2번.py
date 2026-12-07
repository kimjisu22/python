## 연습문제 2번
## 다음은슈퍼마켓의상품가격표이다. 가격표와실행결과를참조해서영수증을
## 출력하는함수를만드시오. 단상품구매개수는사용자가입력한다. 
## 함수명: print_receipt
saeCnt = int(input("새우깡 구매개수: "))
bibiCnt = int(input("비비빅 구매개수: "))
chocoCnt = int(input("초코파이 구매개수: "))
madongCnt = int(input("맛동산 구매개수: "))

def print_receipt():
    saePrice = saeCnt * 1200
    print("새우깡 구매 금액: ",saePrice)

    bibiPrice = bibiCnt * 400
    print("비비빅 구매 금액: ",bibiPrice)

    chocoPrice = chocoCnt * 500
    print("초코파이 구매 금액: ",chocoPrice)

    madongPrice = madongCnt * 1500
    print("맛동산 구매 금액: ", madongPrice)
                
print_receipt()

    
    
