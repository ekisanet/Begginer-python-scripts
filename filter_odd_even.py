list2=[]
list1=[]
n=int(input(f'How many numbers do you want to enter :')) 
for i in range(1,n+1):
   num=int(input(f'Enter the numbers{i} :')) 
   if i %2==0:
      list1.append(i)
      print(f' Even numbers:{list1} ')
   else:
      list2.append(i)
      print(f'Odd Numbers:{list2} ')
         
