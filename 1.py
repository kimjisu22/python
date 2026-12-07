import random
random.seed(0)

ranNum_list = []
# print(ranNum_list)
# print(type(ranNum_list))
userNum = []
corretNum = []

# ranNum_list.append(random.randint(1,45))
# ranNum_list.append(random.randint(1,45))
# ranNum_list.append(random.randint(1,45))
# ranNum_list.append(random.randint(1,45))
# ranNum_list.append(random.randint(1,45))
# ranNum_list.append(random.randint(1,45))

print("1부터 45까지의 정수 6개를 입력하세요.")
# FOR문 전환
for i in range(6):
    ranNum_list.append(random.randint(1, 45))
    userNum.append(int(input(f"Number{i}: ")))

    if userNum[i] in ranNum_list:
        corretNum.append(userNum[i])

print("이번주 로또 번호", ranNum_list)
print("내가 선택한 번호", userNum)
print("일치하는 숫자", corretNum)



# weekNum = int(input())
#
# print(weekNum)
