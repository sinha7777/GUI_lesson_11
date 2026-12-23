from tkinter import *
from tkinter.ttk import *

root = Tk()

root.title("Pizza app")
root.geometry("400x400")

title = Label(root,text="Welcome to Pizza Hut")
title.grid(row=0,column=0,columnspan=3,pady=25)

def place_order():
    ans.config(text="Order Placed!")

label_2 = Label(root,text="Select your fav pizza:")
label_2.grid(row=1,column=0,padx=10)

pizza_var = StringVar()

pizza_type = Combobox(root,textvariable=pizza_var,width=15)
pizza_type["values"] = ("Veg pizza","Margarita pizza","Cheese Pizza")
pizza_type.grid(row=1,column=1)

label_3 = Label(root,text="Enter Quantity:")
label_3.grid(row=2,column=0,padx=10)

theNUM = IntVar()

quantity = Combobox(root,textvariable=theNUM,width=15)
quantity["values"] = tuple(range(1001))
quantity.grid(row=2,column=1)

size = StringVar()

r_s = Radiobutton(root,text="Small",variable=size,value="S")
r_s.grid(row=1,column=2,padx=10)

r_m = Radiobutton(root,text="Medium",variable=size,value="M")
r_m.grid(row=2,column=2,padx=10)

r_l = Radiobutton(root,text="Large",variable=size,value="L")
r_l.grid(row=3,column=2,padx=10)

btn = Button(root,text="Place Order",command=place_order)
btn.grid(row=4,column=1,pady=15)

ans = Label(root,anchor="center")
ans.grid(row=5,column=1,pady=10)

root.mainloop()