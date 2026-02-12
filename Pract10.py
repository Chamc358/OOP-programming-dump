from graphix import Point


class MyPoint:

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def move(self, dx, dy):
        self.x += dx
        self.y += dy

    def __str__(self):
        return f"MyPoint({self.x}, {self.y})"


class MyCircle:
    
    def __init__(self, radius: int):
        self.centre = MyPoint
        self.radius = radius
        self.fill_colour = "white"
        self.outline_colour = "black"
        
class GradeBook:
    def __init__(self):
        self.grade = []
        
    def add_grade(self, grade):
        self.grade.append(grade)
    
    def get_average(self):
        if len(self.grade) == 0:
            return None
        return sum(self.grade) / len(self.grade)
    
    def __str__(self):
        if len(self.grade) == 0:
            return "Gradebook is empty"
        return "Grades are: " + str(self.grade)
    
def test_grade_book():
    gb = GradeBook()
    print(gb)
    
    gb.add_grade(34)
    gb.add_grade(58)
    print(gb)
    print("Avg =", gb.get_average())
            

class Square:

    def __init__(self, p1, side):
        self.outline_colour = "black"
        self.fill_colour = "white"
        self.p1 = p1
        self.side = side
        self.p2 = MyPoint(p1.x + side, p1.y + side)

    def move(self, dx, dy):
        self.p1.move(dx, dy)
        self.p2.move(dx, dy)

    def __str__(self):
        return f"Square({self.p1}, {self.p2})"
    
    def get_perimeter(self):
        return 4 * self.side
    
    def get_area(self):
        return self.side ** 2
    
    def get_centre(self):
        x = (self.p1.x + self.p2.x) // 2
        y = (self.p1.y + self.p2.y) // 2
        return MyPoint(x, y)
    
     
class BankAccount:
    
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance
   
   
def test_bank_account():
    bank = BankAccount("Cameron Chamberlain", 0)
    
    print("Account holder's name is", bank.name)
    print("Account balance is", bank.balance)
    
    bank.balance += 100
    print("Depositing £100 ...")
    print("Bank account for", bank.name, "has", bank.balance)
    
    bank.balance -= 50
    print("Withdrawing £50 ...")
    print("Bank account for", bank.name, "has", bank.balance)
    
    bank.balance -= 100
    print("Withdrawing £100 ...")
    print("Bank account for", bank.name, "has", bank.balance)


class HotelRoom:
    
    def __init__(self, room_number: int):
        self.room_number = room_number
        self.guest_name = None

    def check_in(self, guest_name: str):
        self.guest_name = guest_name

    def check_out(self):
        self.guest_name = None

    def is_occupied(self):
        return self.guest_name is not None

    def __str__(self) -> str:
        if self.is_occupied():
            return "Room number " + str(self.room_number) + " is occupied by " + self.guest_name
        else:
            return "Room number " + str(self.room_number) + " is vacant"


def test_hotel_room():
    room = HotelRoom(101)

    print(room)

    room.check_in("Winston")
    print(room)

    room.check_out()
    print(room)
    

def test_circle():
    circle = MyCircle(30)
    
    print("Circle outline colour is", circle.outline_colour)
    print("Circle fill colour is", circle.fill_colour)
    print("Circle radius is", circle.radius)
        

def test_square():
    p = MyPoint(100, 50)
    square = Square(p, 50)
    
    print("Square's fill colour is", square.fill_colour)
    print("Square's outline colour is", square.outline_colour)
    
    square.fill_colour = "red"
    print("Changing square's fill colour to red ...")
    print("Square's fill colour is", square.fill_colour)
    
    square.outline_colour = "blue"
    print("Changing square's outline colour to blue ...")
    print("Square's outline colour is blue")
    
    print("Square's perimeter is", square.get_perimeter())
    print("Square's area is", square.get_area())
    print("Square's centre is", square.get_centre())
    

#     print("square's side length is", square.side)  # 50
#     print("square's p1 is", square.p1)  # MyPoint(100, 50)
#     print("square's p2 is", square.p2)  # MyPoint(150, 100)
# 
#     square.side = 100
#     print("After changing square's side length to 100 ...")
#     print("square's side length is", square.side)  # 100
# 
#     square.move(10, -20)
#     print("After the move ...")
#     print("square's side length is", square.side)  # 100
#     print("square's p1 is", square.p1)  # MyPoint(110, 30)
#     print("square's p2 is", square.p2)  # MyPoint(160, 80)

#     print(square)  # Square(MyPoint(110, 30), MyPoint(160, 80))



def test_my_point():
    my_point = MyPoint(100, 50)
    print("my_point's x coordinate is", my_point.x)  # 100
    print("my_point's y coordinate is", my_point.y)  # 50

    my_point.move(10, -20)
    print("my_point's x coordinate is", my_point.x)  # 110
    print("my_point's y coordinate is", my_point.y)  # 30

    print("my_point is:", my_point)  # my_point is: MyPoint(110, 30)


def test_point():
    p = Point(100, 50)
    print("p is of type:", type(p))  # <class 'graphix.Point'>
    print("p's x coordinate is", p.x)  # 100
    print("p's y coordinate is", p.y)  # 50

    p.move(10, -20)
    print("p's x coordinate is", p.x)  # 110
    print("p's y coordinate is", p.y)  # 30

    print("p is:", p)  # p is: Point(110, 30)
    