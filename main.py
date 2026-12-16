from tkinter import *
from tkinter.ttk import*

root = Tk()

root.title("Mathematical Table generator")

title = Label(root,text="Mathematical table")
title.grid(row=0,column=0,columnspan=3,pady=25)

label_2 = Label(root,text="Number and Range:")
label_2.grid(row=1,column=0,padx=10)

theNum = IntVar()

numbers = Combobox(root,textvariable = theNum,width=5)
numbers["values"] = tuple(range(101))
numbers.grid(row=1,column=1)

endVal = IntVar()

r10=Radiobutton(root,text="10",variable=endVal,value=10)
r10.grid(row=1,column=2,padx=30)

r20=Radiobutton(root,text="20",variable=endVal,value=20)
r20.grid(row=2,column=2,padx=30)

r30=Radiobutton(root,text="30",variable=endVal,value=30)
r30.grid(row=3,column=2,padx=30)

endVal.set(10)

def generate_ans ():
    table = ""
    number = theNum.get()
    value = endVal.get()
    for i in range(value+1):
        table += str(number)+" X "+str(i)+" = "+str(number*i)+"\n"

    ans.config(text=table)


btn = Button(root,text="Generate",command=generate_ans)
btn.grid(row=4,column=1,)

ans = Label(root,anchor="center")
ans.grid(row=5,column=1,pady=25)

root.mainloop()