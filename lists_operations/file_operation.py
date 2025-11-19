import time
import datetime
with open('student.txt','r') as file:
    content=file.readlines()
    for row in content:
        time.sleep(4)
        print(row)
current_day=datetime.date.today()
print(f'THE INFO WAS PUBLISHED ON: {current_day} by "EKISA JUMA"')
    