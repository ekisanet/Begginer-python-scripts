class UserNotFoundError(Exception):
   pass  
import random
username=True
password=True
user1=(username.random()).lower()
user2=(username.random()).upper()
user3=user1+user2
pass1=(password.random()).lower()
pass2=(password.random()).upper()
pass3=pass1+pass2
try:
    def show_username(): 
        if user1==True:
           print(user1.get())
        elif user2==True:
           print(user2.get())
        elif user3==True:
           print(user3.get())

        else:
           print("Username does not exist")


        def show_password(): 
           if pass1==True:
              print(pass1.get())
           elif pass2==True:
              print(pass2.get())
           elif pass3==True:
              print(pass3.get())

           else:
               print("Password does not exist")
except  UserNotFoundError as e:
   print(f"Username Error{e}") 






   
