import datetime
x=datetime.date.today()
print(f'Month:{x.month}')
print(f'Month:{x.year}')
try:
    total=float(input("Enter amount for their total purchase: "))
    if total<50:
        total+=10
        print(f"Your final total is:{total:2f} and youve purchased on {x}")
    else:
       print("Shipping is free!")
except ValueError:
    print('Valid Input')

    