#open a file and check if exists and count lines,word,characters and handle exceptions
import os

filename=input("Enter the filename:")
try:
    if os.path.exists(filename):
        with open(filename,'r')as file:
            lines=file.readlines()#Reads all the lines to list
            #count lines
            total_lines=len([line for line in lines if line.strip()])#Exclude empty lines
             #count words
            total_words=sum(len(line.split() for line in lines))
            #count characters
            total_chars=sum(len(line)for line in lines)
            #Displaying results
            print(f"Total lines:{total_lines}")
            print(f"Total words:{total_words}")
            print(f"Total Characters:{total_chars}")
    else:
        print("File Not Found")
except FileNotFoundError:
    print("The file is not found or does not exist")
except Exception as e:
    print(f"An error occurred{e}")
         