# 사용자로부터 키(cm)와 몸무게(kg)를 입력받아 BMI를 계산하고 비만여부를 알려주는 프로그램을 모듈을 활용하여 작성하시오.
import bmi_module # 모듈 임포트
cm = float(input("키: ")) #입력받는걸 메인에
kg = float(input("몸무게: "))

calBmi= bmi_module.calculate_bmi(kg,cm) # 변수 = 모듈.함수명(입력받는 매개변수)
bmi_module.get_bmtatus(calBmi) # 모듈.출력할함수(아까받은 변수)


