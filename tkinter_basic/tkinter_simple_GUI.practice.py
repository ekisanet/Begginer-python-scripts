
def click():
    
    print("Fill in the text box")

def submit():
    username=entry.get()
    print("You entered:"+username)
def delete():
    entry.delete(0,50)


from tkinter import*
window=Tk()
window.geometry("500x500")
window.title("GHOSTLY WISHES!")
#icon=PhotoImage(file="C:\Users\Admin\Desktop\VishaPlayer\DSC_0052.JPG")
#window.iconphoto(True,icon)
label=Label(window,text="GHOST ARENA ",font=('Arial',30,'bold'),fg='white',bg="black",relief=RAISED)
label.pack()
button=Button(window,text="click me!",command=click,font=("Comicm Sans",30),fg="red",bg="black",state=ACTIVE)
button.pack()

entry=Entry(window,font=("Calibri",20),fg='black',bg='white')
entry.pack()
submit_button=Button(window,text="submit",command=submit,font="bold")
submit_button.pack(side=RIGHT)

delete_button=Button(window,text="Delete",command=delete,font="bold")
delete_button.pack(side=RIGHT)

window.mainloop()