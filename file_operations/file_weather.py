# writing to the file
with open('weather.txt', 'w') as file:
    file.writelines('Today is sunny.\n Yesterday was windy in the same code.')

#readin the file
with open('weather.txt','r') as file:
    content=file.read()
    print(content) 


    
