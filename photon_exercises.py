# # #N0.9
# # class Tasklist:
# #     tasks =[]

# #     def add (self,task):
# #         self.tasks.append(task)
# #         return

# # home=Tasklist()
# # school=Tasklist()
# # home.add("buy rice")
# # print(home.tasks)
# # print(school.tasks)

# # #No.10

# # class OrderLine:
# #     def __init__(self,name,unit_price,quantity=1):
# #         self.name=name
# #         self.unit_price=unit_price
# #         self.quantity=quantity
# #     def subtotal(self):
# #         print (self.unit_price * self.quantity)
    
# # line=OrderLine("Tea",60,2)
# # line.subtotal()
# # line.quantity=3
# # line.subtotal()

# # print(line.subtotal)

# class Student:
#     def __init__(self,student_id,name):
#         self.student_id=student_id
#         self.name=name
    
#     def __repr__(self):
#         return f"Student({self.student_id},{self.name})"

#     def __eq__(self,other):
#         return self.student_id==other.student_id and self.name==other.name

# a=Student(42,"Mai")
# b=Student(42,"Mai")
# c=Student(43,"Mai")

# print(a == b)
# print(a == c)
# print(repr(a))

# # #No-11

# # class Duration:
# #     def __init__(self,minutes,seconds):
# #         self.minutes=minutes
# #         self.seconds=seconds

# #     def __lt__(self):
# #         return self.minutes<0
# #     def total(self,a,b):
# #         return a+b
# #     def __str__(self):
# #         return f"{self.minutes} {self.seconds}s"
    
# # a=Duration(1,50)
# # b=Duration(0,25)


# # #NO=13

# # class GuestList():
# #     def __init__(self,guests):
# #         self.guests=guests

# #     def inbite(self):
# #         if 
# #     def __contains__(self, name):
# #         return name in self.guests

# # guests = GuestList()
# # guests.invite("Mali")
# # guests.invite("mali")
# # guests.invite("Nok")

# # print(len(guests))

# #No-4

# visits = 10
# def visit():
#     global visits
#     visits += 1
#     return visits


# print(visit())
# print(visit())
# print(visits)

# #no=5
# def make_tally(start=0):
#     def add(amount=1):
#         nonlocal start
#         return


# #NO=6

# class Player:
#     def __init__(self,name,level=1):
#         self.name=name
#         self.level=level

# a=Player("mai")
# b=Player("Nok",3)
# a.name="Mali"
# print(a.name , a.level)
# print(b.name  , b.level)

# #no 7

class Player:
    def __init__(self,name,level=1,point=0):
        self.name=name
        self.level=level
        self.point=point
    def earn(self,amount):
        print(f"{self.point}
              +{amount}")
    
    def spend(self,s_amount):
        print(f"{self.point} -{self.s_amount}")
    
a=Player("mai")
b=Player("Nok")
a.earn(2)
a.earn(3)

a.name="Mali"
print(a.name , a.point)
