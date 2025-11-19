def submit():
    username=entry1.get()
    if username.startswith("F"):
        print("Thank you for typing shit bitch ass nigga!")
        
    else:
        print("You Entered:"+username)    

from tkinter import*
root=Tk()
root.geometry("500x500")
root.title("PRACTICE SET")
root.config(background="black")
label1=Label(root,text="Welcome To Practice Set",font=("Calibri",40,"bold"),fg="black",bg="white")
label1.pack()
#label2=Label(root,text="Mind your Language",font=("Calibri",40,"bold"),fg="black",bg="white",state=DISABLED)
#label2.pack()
entry1=Entry(root,font=("New Times Roman",30,'bold'),fg="black",bg="white")
entry1.pack()
entry1.insert(0,"Binary Ghost")
button1=Button(root,text="Submit",command=submit)
button1.pack()

root.mainloop()