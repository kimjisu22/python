# class Cat: #클래스
#     def meow(self): 메소드
#         print("야오야옹")
#
# nabi=Cat() #메소드 호출
# nabi.meow()

# class Dog:
#     def bark(self):
#         print("멍멍")
# my_dog = Dog() #인스턴스 = 클래스명()
# my_dog.bark() #인스턴스.메서드

# 생성자를 가진 Cat클래스의 정의와 인스턴스 생성 __init__()
# class Cat:
#     def __init__(self, name, color='흰색'):
#         self.name = name
#         self.color = color
#
#     def meow(self):
#         print('내이름은 {}, 색깔은 {}, 야옹야옹~~'. format(self.name, self.color))
# nabi = Cat('나비','검정색')
# nero = Cat('네로')
# mimi = Cat('미미', '갈색')

# nabi.meow()
# nero.meow()
# mimi.meow()

# 1.p.22 퀴즈
# class Dog:
#     def __init__(self, name):
#         self.name = name
#
#     def bark(self):
#         # print('{}:멍멍'.format(self.name))
# # 윗줄과 다른형태인데 같은 방법
#       print(self.name,":멍멍")
#
# my_dog = Dog('Jindo')
# my_dog.bark()

# p.24 퀴즈4
# class Rectangle:
#     def __init__(self, width, height):
#         self.width = width
#         self.height = height
#
#     def area(self):
#         print(self.width * self.height)
#
# my_rectangle = Rectangle(width=5, height=3)
# my_rectangle2 = Rectangle(width=7, height=5)
# my_rectangle3 = Rectangle(width=3, height=5)
#
# my_rectangle.area()
# my_rectangle2.area()
# my_rectangle3.area()

# 다른방법으로 풀어보기 아마 원래 정답에 가깝도록
# class Rectangle:
#     def __init__(self, width, height):
#         self.width = width
#         self.height = height
#
#     def area(self):
#         #
#         return self.width * self.height
#
#     def info(self):
#         print(f"width:{self.width}")
#         print(f"height:{self.height}")
#         print(f"area:{self.area}")
#
# my_rectangle = Rectangle(5,3)
# my_rectangle.info()


# 퀴즈5
# -> 이 방법의 단점은 계속 불러야하니까 def info를 사용해서 한번에 하도록 하는게 효율적이다
# class Rectangle:
#     def __init__(self, width, height):
#         self.width = width
#         self.height = height
#
#     def area(self):
#         print(self.width * self.height)
#
#     def len(self):
#         print(self.width + self.height)
#
# my_rectangle = Rectangle(width=5,height=3)
# my_rectangle.area()
# my_rectangle.len()


# 정답
# class Rectangle:
#     def __init__(self, width, height):
#         self.width = width
#         self.height = height

    # def area(self):
    #     """사각형의 면적을 계산하여 반환합니다"""
#       return self.width * self.height

#   def perimeter(self):
#         """사각형의 둘레를 계산하여 반환합니다"""
#       return 2 * (self.width + self.height)

#   def info(self):
#         """사각형의 정보를 출력합니다"""
#     print(f"사각형의 가로: {self.width}")
#     print(f"사각형의 높이: {self.height}")
#     print(f"사각형의 면적: {self.area}")
#     print(f"사각형의 둘레: {self.perimeter}")

# rect = Rectangle(5,3)
# rect.info()

