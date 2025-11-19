try:
    with open('student.txt','w')as file:
        
        content=file.write(input("Enter the name of the new Student:"))  
    with open('student.txt','r')as file:
        content=file.read()
        print(content)
except FileNotFoundError:
    print("File not found.Creating a new file.")
except PermissionError:
    print("No pemission to read and write the file.")    
except:
    print("An Error occurred along the way")    
finally:
    print("Student list updated succesfully")    