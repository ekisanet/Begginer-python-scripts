import os  # this  modules is imported to check for file existance  
#opening a file , if exists
try:
    filename=input("Enter the file name:")
    if os.path.exists(filename):# checking if  a file exists
        with open(filename,'r') as file:
            content=file.read()
            print(content)
            print(f"File :{filename} successfully opened")
            print(f"Number of lines is {len(content)}")
            
#Handling file operations
except FileNotFoundError:        

        print("File is Not Found ")

except PermissionError:
     print("Permission not accessible ")

