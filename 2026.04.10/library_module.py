# 사용자가 건들 수 있는거 모듈에 못넣음 (더하기 빼기 등)
# 책 추가 함수
def addBook(dict_1):
    bookName = input("등록할 도서명: ")
    dict_1[bookName] = True
    print("등록 완료")
    print("--------------------")

def borrow_book(dict_1):
    borrowName = input("대출할 도서명: ")
    dict_1[borrowName] = True
    print("대출 완료")
    print("--------------------")

def return_book(dict_1):
    returnName = input("반납할 도서명: ")
    dict_1[returnName] = True
    print("반납 완료")