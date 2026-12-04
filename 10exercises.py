class BusRoute:
    def __init__(self,number,destination):

        self.number=number
        self.destination=destination

    def __str__(self):
        return f"Bus  {self.number} to {self.destination}"
    def __repr__(self):
        return  f"BusRoute({self.number}, '{self.destination}')"

route =BusRoute(7, "Central Station")
print(route)
print([route])



class RaceResult:
    def __init__(self,name,seconds):
        self.name=name
        self.seconds=seconds 

    def __lt__(self,other):
        return self.seconds <= other.seconds


results=[
    RaceResult("Nok",12),
    RaceResult("Mai",12),
    RaceResult("Kit",10)
]
for result in sorted(results):
    print(result.name)



# class Move:                              8888
#     def __init__(self,dx,dy):
#         self.dx=dx
#         self.dy=dy

#     def __add__(self,other):
#         return  self.dx + other.dx and self.dy+other.dy
    
#     def __eq__(self,another):
#         return self.dx == another.dx 
#     def __str__(self):
#         return f"dx={self.dx},dy={self.dy}"
    
# first=Move(2,1)
# second=Move(-2,4)
# combined= first + second

# print(combined==Move(0,5))
# print(combined== Move(5,0))
# print(first.dx,first.dy)