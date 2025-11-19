import csv
with  open("Table.csv","w", newline='') as file:
    content=csv.writer(file)
    content.writerow(["NAME",'AGE','SALARY'])
    content.writerow(['Angella','22','34000'])
    content.writerow(['Gabby','23','45000'])
    content.writerow(['Cherono','19','45000'])
    content.writerow(['Chemjor','19','38000'])
    content.writerow(['Jmaes','24','56000'])

    print('File created successfulluy')

with open('Table.csv','r') as file:
    content=csv.reader(file)
    for row in content:
        print(row)



