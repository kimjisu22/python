# bmi구하기
def calculate_bmi(kg,cm): #def 함수명(메인에서 매개변수)
    bmi = int(kg / (cm * cm)) #
    return bmi #입력받은 값을 리턴

def get_bmi_status(bmi): #def 함수명(매개변수)
    if(bmi < 18.5):
        print("건강상태: 저체중")
    elif(18.5<= bmi < 23 ):
        print("건강상태: 정상")
    elif(23<= bmi < 25):
        print("건강상태: 과체중")
    elif(25<=bmi):
        print("건강상태: 비만")
    else:
        print("건강상태: 모름")



