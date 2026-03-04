# def nasiruddind(Abbas_ke_ki_bolbe):
#     print(f"{Abbas_ke_ki_bolbe} Mirza Abbas")

# abbas = input("enter anything you wanna say to abbas bro:")
# print = nasiruddind(abbas)


def greet(name ="fariza",msg = "good oporanho" ):#default argumemts
    """doc_strings: we are learning different ways of arguments"""
    wishing = f"Hello,{name},{msg}"
    return wishing

message = greet("ahnaf", "good evening")#positional arguments
print(message)

message2 =greet(msg ="Good Night", name = "faiyaz")#parameter arguments
print(message2)

message3 = greet()#default arguments
print(message3)
print(f"{greet.__doc__}")

#shei too