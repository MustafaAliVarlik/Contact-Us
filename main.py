from ipaddress import summarize_address_range
from tkinter import *

window = Tk()
window.title("Contact Us")
window.minsize(width=450,height=300)

welcome_label = Label(text="WELCOME")
welcome_label.config(bg="RED")
welcome_label.config(fg="yellow")
welcome_label.grid(row=1,column=2)

name_label = Label(text="Name :")
name_label.config(fg="black")
name_label.grid(row=2,column=0)

surname_label = Label(text="Surname :")
surname_label.config(fg="black")
surname_label.grid(row=3,column=0)

phone_label = Label(text="Phone :")
phone_label.config(fg="black")
phone_label.grid(row=4,column=0)

mail_label = Label(text="Mail :")
mail_label.config(fg="black")
mail_label.grid(row=5,column=0)

subject_label = Label(text="Subject :")
subject_label.config(fg="black")
subject_label.grid(row=6,column=0)

name_entry = Entry()
name_entry.config(width=35)
name_entry.grid(row=2, column=2)
name_entry.focus()

surname_entry = Entry()
surname_entry.config(width=35)
surname_entry.grid(row=3, column=2)

phone_entry = Entry()
phone_entry.config(width=35)
phone_entry.grid(row=4, column=2)

mail_entry = Entry()
mail_entry.config(width=35)
mail_entry.grid(row=5, column=2)

subject_entry = Entry()
subject_entry.config(width=35)
subject_entry.grid(row=6, column=2)

about_lb = Listbox()
about_lb.grid(row=8, column=2)
about_lb.config(width=35)

def button_selected():
    print(name_entry.get())
    print(surname_entry.get())
    print(phone_entry.get())
    print(mail_entry.get())
    print(subject_entry.get())
    about_lb.insert(1, f"Your Name : {name_entry.get()}")
    about_lb.insert(1, f"Your Surname : {surname_entry.get()}")
    about_lb.insert(1, f"Your Phone : {phone_entry.get()}")
    about_lb.insert(1, f"Your Mail : {mail_entry.get()}")
    about_lb.insert(1, f"Subject : {subject_entry.get()}")

save_button = Button(text="Save",command=button_selected)
save_button.config(width=30)
save_button.config(bg="Black")
save_button.config(fg="Red")
save_button.grid(row=7,column=2)

window.mainloop()