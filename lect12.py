from tkinter import Tk, Button

def handler():
    print("Button clicked!")

def main():
    root = Tk()

    button = Button(root, text="Click Me", command=handler)
    button.pack()
    root.mainloop()

main()