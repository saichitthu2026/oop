# class Person:
#     def __init__(self,name):
#         self.name=name
#     def greet(self):
#         print("Hello, my name is " , self.name)
# p1=Person("mya mya")
# p1.greet()


# class Calcular:
#     def add(self,a,b):
#         return a+b
#     def multiply(self,a,b):
#         return a*b
# cal=Calcular()
# print(cal.add(2,4))

# print(cal.multiply(4,6))

# class Person:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age

#     def get_info(self):
#         return f"{self.name} is {self.age} years old"

# p1=Person("mya mya ",55)
# print(p1.get_info())

# class Person:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#     def cele(self):
#         self.age += 1
#         print(f"Happu birthday you are now {self.age}")
# p1=Person("lin",33)
# p1.cele()
# p1.cele()

# class Person:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#     def __str__(self):
#         return f"{self.name }is{self.age}"
# p1=Person("Ema",22)
# print(p1)

class Playlist:
    def __init__(self,name):
        self.name=name
        self.songs=[]
    def add_song(self,song):
        self.songs.append(song)
        print(f"Added:{song}")
    def remove_song(self,song):
        if song in self.song:
            self.songs.remove(song)
            print(f"Removed:{song}")
    def show_songs(self):
        print(f"Playlist {self.name}:")
        for song in self.songs:
            print(f"{song}")
my_play = Playlist("Fover")
my_play.add_song("Bohemian")

my_play.add_song("staiway")
my_play.show_songs()
