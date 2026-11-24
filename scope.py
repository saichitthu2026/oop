# def myfun():
#     x=300
#     print(x)
# x=500



# x="global"

# def outer():
#     global x
#     x="enclosing"
#     def inner():
#         global x 
#         x="local"
#         print("Inner:",x)
#     inner()
#     print("outer:",x)
# def power():
#     global x
#     x="nano"
# power()
# print("power:",x)
    
        
# outer()
# print("Global:",x)


x=300   
def myfun():
    print(x)

myfun()
print(x)

x=300
def myfun():
    x=200
    print(x)
myfun()
print(x)

def myfun():
    global x
    x=200
myfun()
print(x)

x=300
def myfun():
    global x
    x=200
myfun()
print(x)

def myfun():
    x="jane"
    def myfun():
        nonlocal x
        x="Hello"
    myfun()
    return x

print(myfun())

x = "global"

def outer():
  global x
  x = "enclosing"
  def inner():
    global x
    x = "local"
    print("Inner:", x)
  inner()
  print("Outer:", x)

outer()
print("Global:", x)