# # class Person:
# #     def __init__(self,name):
# #         self.name=name

# #     def __str__(self):
# #         return f"{self.name}"

# # p1=Person("mya mya")
# # print(p1)


# class Person:
#   def __init__(self, age):
#     self.age = age

#   def __str__(self):
#     return f"{self.age}"

# p2= Person(36)

# print(p2)

# class Person:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#     def __str__(self):
#        return f"{self.name},{self.age}"
#     def __repr__(self):
#        return f"Person(name={self.name}, age={self.age})"
# p1=Person("Mya Mya",26)
# print(p1)
# print(repr(p1))


# class Person:
#     def __init__(self,name,age):
#        self.name=name
#        self.age=age

#     def __eq__(self,other):
#        return self.name== other.name and self.age==other.age

# p1=Person("Mg Hla ",33)
# p2=Person("Mya Mya ",22)
# print(p1==p2)


# class Person:
#     def __init__(self,name,age):
#        self.name=name
#        self.age=age
#     def __add__(self,other):
#        return self.age + other.age
#     def __eq__(self,other):
#            return self.name== other.name and self.age==other.age
# p1=Person("mya mya ",33)
# p2=Person("Hla Hla ",22)
# print(p1+p2)
# print(p1==p2)


# class Person:
#     def __init__(self,name):
#         self.name=name

#     def __len__(self):
#         return len(self.name)
# p1=Person(["Nay","MG","Mya"])
# # print(len(p1))

# class Person:
#     def __init__(self,name,age):
#        self.name=name
#        self.age=age

        
#     def __lt__(self,other):
#         return self.age < other.age

# p1=Person("M",44)  
# p2=Person("D",12) 

# print( p1 < p2 )     



# class Person:
#     def __init__(self,name):
#         self.name=name
#     def __contains__(self, girl):
#         return girl in self.name

# p1=Person(["m","d","f"])
# print("d" in p1)    


# class ClickCounter:
#     def __init__(self):
#         self.click=0

#     def __call__(self):
#         self.click += 1 
#         return self.click
# B1=ClickCounter()
# print(B1())
# print(B1())
# print(B1())


class Sg:
    def __init__(self,name,title,time):
      self.name=name
      self.title=title
      self.time=time
    def __str__(self):
      return f"Name={self.name},Title={self.title},Time={self.time}"
    
S1=Sg("MoeMoe","A Chit","23")
S2=Sg("Nay","BOBO",45)
S3=Sg("CC","Eboom",23)
S4=Sg("MoeMoe","A Chit","23")


class Playlist:
  def __init__(self, name):
    self.name = name
    self.songs = []

  def add_song(self, song):
    self.songs.append(song)
    print(f"Added: {song}")

  def remove_song(self,song):
    if self.song in self.songs:
      self.songs.remove(song)
      print(f"Removed: {song}")
  
  
  
#   def __eq__(self,other):
#     return self.name==other.name and self.title==other.title and self.time== other.title
#     if Sg in self.songs:
#         self.song.remove(Sg)
#         print(f"{Sg}")

  

  def show_songs(self):
    print(f"Playlist '{self.name}':")
    for song in self.songs:
      print(f"- {song}")

my_playlist = Playlist("Favorites")
my_playlist.add_song(S1)
my_playlist.add_song(S2)
my_playlist.add_song(S3)
my_playlist.add_song(S1)