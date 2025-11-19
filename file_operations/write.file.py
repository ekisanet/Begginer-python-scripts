import os
try:
    with  open  ('speed.txt', 'w') as file:
        file.writelines('People have speed \n Animals have speed')
        
    if os.path.exists('speed.txt'):
        with open('speed.txt','r') as file:
            content=file.read()
            print(content)
    else:
         print('File Not Found')

except FileNotFoundError:
    print("File not found.")   