# with open("mm.txt", "a") as f:
#     a=f.write("I Love You  Baby 1212121 ")
    
# print(a)

with open("mm.txt", "a") as f:
    f.write("I Love You Baby 1212121\n")

with open("mm.txt", "r") as f:
    print(f.read())