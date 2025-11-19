import tkinter as tk

def display_text():
    user_input = entry.get()  # Get the text from the entry widget
    label.config(text=user_input)  # Update the label with the input text

# Create the main window
root = tk.Tk()
root.title("Text Display App")
root.geometry("300x200")

# Create and pack widgets
label = tk.Label(root, text="Enter something:")
label.pack()

entry = tk.Entry(root)
entry.pack()

button = tk.Button(root, text="Display", command=display_text)
button.pack()

# Start the main loop
root.mainloop()

