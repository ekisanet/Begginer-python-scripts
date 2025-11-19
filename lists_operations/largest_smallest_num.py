#write a function that takes a list of integers and retuns the smallest and largest values as output
#You are not allowed to use python built in funcion such as max() and min() functions
def  find_largest_and_smallest(lst):
  
#each time through the loop, we're checking every single element, not just the first one.
   largest=lst[0]
   smallest=lst[0]
   
   for num in lst:
       if num>largest:
           largest=num
       if num<largest:
           smallest=num



   return smallest,largest
# Test the function
numbers = [45, 2, 89, 33, 67, 12, 5, 99, 23]
smallest,largest =find_largest_and_smallest(numbers)
print(f"Smallest: {smallest}, Largest: {largest}")


   

