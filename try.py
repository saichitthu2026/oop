# try:
#     print(x)
# except:
#     print("An exception occurred")


# try:
#     print(x)
# except NameError:
#     print("Variable x is not defined ")
# except:
#     print("Something else went wrong")


# try:
#     f=open("demofile.txt")
#     try:
#         f.write("Lorum Ipsum")
#     except:
#         print("So,ething went wrong when writing to the file")
#     finally:
#         f.close()
# except:
#     print("Something went wrong when opening the file")

def errorfun():
    x = -1
    if x < 0:
        raise Exception("Sorry, no numbers below zero")
    else:
        print('number is ok')
try:
    errorfun()
except:
    print("error")


def errorlean():
    x="Hello"
    if not type(x)is int:
        raise NameError("only integers")
   
# try:
#     errorlean()
# except:
#     print(" is error")    