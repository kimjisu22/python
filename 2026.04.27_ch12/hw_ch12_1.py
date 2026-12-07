# 1.
import math

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def distance_from_origin(self):
        return math.sqrt(self.x**2 + self.y**2)

    def info(self):
        print(f"현재좌표:{self.x,self.y}")
        print(f"원점까지의 거리: {self.distance_from_origin()}")

my_point = Point(3,4)
my_point.info()
