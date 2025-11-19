
def check_x(x):
    if x>18:
        print("You are eligible")
    else:
        print("You are not  eligible")  

try:
    x=int(input("Enter your age:"))
    check_x(x)
except ValueError:
        print("Not elligible.Value deleted  successfully")



