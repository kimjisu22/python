# AI기초 프로그래밍 기말고사
# 1.
# animals = ['dog', 'cat', 'rabbit']
# for i in animals:
#     print(len(i))

# 2.
# my_list = [1,2,3]
# my_list.append(4)
# my_list.append([5,6])
# print(my_list)

# 3.
# text = "정보처리기사 시험 합격"
# result = text.split()
# print(result)

# 4.
# my_list = [1,2,3,4,5]
# new_list = my_list[1:4]
# print(new_list)

# 5.
# a = [0,10,20,30,40,50,60,70,80,90]
# print(a[:7:2])

# 6.
# a = [1,2,[3,4,['life','is']]]
# print(a[2][2][0])

# 7.
# a = "REMEMBER NOVEMBER"
# b= a[0:3] + a[12:16]
# c = "R AND %s" % "STR"
# print(b+c)

# 8.
# a = [1,2,3,4,5]
# b = list(map(lambda num : num + 100, a))
# print(a)

# 9.
# asia = {'한국', '중국', '일본'}
# asia.add('베트남')
# asia.remove('일본')
# asia.update({'한국', '홍콩', '태국'})
# print(asia)

# 10.
# a = 'engineer information programming'
# b = a[:3]
# c = a[4:6]
# d = a[29:]
# e = b + c + d
# print(e)

# 11.
# x,y = input("x,y의 값을 콤마로 구분하여 입력: ").split(",")
# print("x의 값: ",x)
# print("y의 값: ",y)

# 12.
# a = ['Seoul', 'Kyeonggi', 'Incheon', 'Daejeon','Daegu','Pusan']
# str01 = 'S'
#
# for i in a:
#     str01 = str01 =i[1]
# print(str01)

# 13.
# def cnt(str,p):
#     result = 0;
#     for i in range(len(str)):
#         sub = str[i:i+len(p)]
#         if sub == p:
#             result += 1
#     return result
# str = "abdcabcabca"
# p1 = "ca"
# p2 = "ab"
# print((f'ab{cnt(str,p1)} ca{cnt(str,p2)}'))

# 14.
def func(lst):
    for i in range(len(lst) // 2):
        lst[i], lst[-i-1] = lst[-i-1], lst[i]
lst = [1,2,3,4,5,6]
func(lst)

print(sum(lst[::2]) - sum(lst[1::2]))