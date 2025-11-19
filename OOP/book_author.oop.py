class Author:
    def __init__(self,name,nationality):
        self.name=name
        self.nationality=nationality

class Book:
    def __init__(self,title,year,author):
        self.title=title
        self.year=year
        self.author=author


    def display(self):
        print(f'Title :{self.title}')    
        print(f'Year :{self.year}')
        print(f'Name :{self.author.name}')
        print(f'Nationality :{self.author.nationality}')  
        

author1=Author('Oburedi','Kenyan')
book1=Book("Changes",2010,author1)
book1.display()

