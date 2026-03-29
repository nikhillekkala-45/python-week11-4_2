from tkinter import *
root=Tk()
root.title('Example of RadioButton')
root.geometry('400x350')
var=IntVar(value=0)
def show_button():
    print(f'Selected option:{var.get()}')
Radiobutton1=Radiobutton(root,text='option 1',variable=var,value=1,command=show_button)
Radiobutton1.pack()
Radiobutton2=Radiobutton(root,text='option 2',variable=var,value=2,command=show_button)
Radiobutton2.pack()
Radiobutton3=Radiobutton(root,text='option 3',variable=var,value=3,command=show_button)
Radiobutton3.pack()
root.mainloop()
