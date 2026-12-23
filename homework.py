from tkinter import *
from tkinter.ttk import *

root = Tk()

root.title("Student Registration")
root.geometry("400x350")

def enroll():
    course = course_var.get()
    timing = batch.get()
    ans.config(text="Registered for "+course+" in the "+timing)

title = Label(root,text="Coding Class Registration")
title.grid(row=0,column=0,columnspan=3,pady=25)

label_2 = Label(root,text="Select Your Course:")
label_2.grid(row=1,column=0,padx=10)

course_var = StringVar()

courses = Combobox(root,textvariable=course_var,width=20)
courses["values"] = ("Python","Game Development","Web Design")
courses.grid(row=1,column=1)

label_3 = Label(root,text="Select Batch Timing:")
label_3.grid(row=2,column=0,padx=10,pady=15)

batch = StringVar()

r_m = Radiobutton(root,text="Morning (10 AM)",variable=batch,value="Morning Batch")
r_m.grid(row=3,column=0,padx=10)

r_e = Radiobutton(root,text="Evening (5 PM)",variable=batch,value="Evening Batch")
r_e.grid(row=3,column=1,padx=10)

btn = Button(root,text="Enroll Now",command=enroll)
btn.grid(row=4,column=0,columnspan=2,pady=25)

ans = Label(root,anchor="center")
ans.grid(row=5,column=0,columnspan=3,pady=10)

root.mainloop()