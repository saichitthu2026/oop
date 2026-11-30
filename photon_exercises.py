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

# #No.10

# class OrderLine:
#     def __init__(self,name,unit_price,quantity=1):
#         self.name=name
#         self.unit_price=unit_price
#         self.quantity=quantity
#     def subtotal(self):
#         print (self.unit_price * self.quantity)
    
# line=OrderLine("Tea",60,2)
# line.subtotal()
# line.quantity=3
# line.subtotal()

# print(line.subtotal)

# #No-11                                           Right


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


# #NO=13

# # class GuestList():
# #     def __init__(self,guests):
# #         self.guests=guests

# #     def inbite(self):
       
# #     def __contains__(self, name):
# #         return name in self.guests

# # guests = GuestList()
# # guests.invite("Mali")
# # guests.invite("mali")
# # guests.invite("Nok")

# # print(len(guests))

# # No-4                              right

# visits = 10
# def visit():
#     global visits
#     visits += 1
#     return visits


# print(visit())
# print(visit())
# print(visits)

# # #no=5
# # def make_tally(start=0):
# #     def add(amount=1):
# #         nonlocal start
# #         return


# #NO=6                                        right

# class Player:
#     def __init__(self,name,level=1):
#         self.name=name
#         self.level=level

# a=Player("mai")
# b=Player("Nok",3)
# a.name="Mali"
# print(a.name , a.level)
# print(b.name  , b.level)

# # #no 7

# # class Player:
# #     def __init__(self,name,level=1,point=0):
# #         self.name=name
# #         self.level=level
# #         self.point=point
# #     def earn(self,amount):
# #         print(f"{self.point}
# #               +{amount}")
    
# #     def spend(self,s_amount):
# #         print(f"{self.point} -{self.s_amount}")
    
# # a=Player("mai")
# # b=Player("Nok")
# # a.earn(2)
# # a.earn(3)

# # a.name="Mali"
# # print(a.name , a.point)
# # 

# #No-1                                          right
# def minutes_to_seconds(minutes):
#     return (minutes * 60)
# print(minutes_to_seconds(3)+minutes_to_seconds(2))

# # No3                                         right
# def splist_bill(total,/,*,people):
#     return total/people
# print(splist_bill(120,people=4))
# # print(splist_bill(total=120, people=4))
# # splist_bill(120,4)

# #No-5                           *****************************



# # def make_tally():
# #     return lambda a : a + 1

# # red = make_tally()
# # blue= make_tally(10)
# # print(red(),red(2))
# # print(blue(),red(3))

# #No-7                     ****************************** 

# # class Player:
# #     def __init__(self,name,point=0):
# #         self.name=name
# #         self.point=point
        
# #     def spend(self):
# #         if self.spend == self.point:
# #             return self.point += 1
                
                
                
                
# # a = Player("mai")
# # b = Player("Nok")
# # spend()=Player.spend()
# # # a.earn(2)
# # # a.earn(3)

# # a.name="Mali"
# # print(a.spend(6))

# # N0-8
# class TransitPass:
#     def __init__(self,fare=30,cost=1 ) :
#         self.fare=fare
#         self.cost=cost

#     def ride(self,):
#         return f"{self.fare} * {self.cost} " 

# a=TransitPass()
# b=TransitPass()
# b.fare=20
# TransitPass.fare=35
# print(a.cost(2))


def call():
    print('call')
    def insideCaller():
        print('insideCaller')
    return insideCaller
call()
a=call()
a()




class Player:
    def __init__(self,name,point=0):
        self.name=name
        self.point=point

    def earn(self,value):
        self.point += value

    def __str__(self):
        return f"name={self.name}, point={self.point}"
    def spend(self,value1):
        if self.point>= value1:
            self.point -= value1
            return True
        else:
            return False
        
a,b=Player("Mai"),Player("Nok") 
a.earn(2)
a.earn(3)

print(a.spend(6), a.point, b.point)  
print(a.spend(5), a.point)          