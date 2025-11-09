from tkinter import *
import tkinter as tk
from tkinter import messagebox
import os
from tkinter import PhotoImage
from PIL import Image, ImageTk

GUI = Tk()

def submit_order():
    user = username_entry.get()
    pwd = password_entry.get()
    pizza = pizza_spinbox.get()
    size = size_spinbox.get()
    qty = qty_spinbox.get()
    print (pizza)


    if pizza == "Margherita":
        image = Image.open("cheese.png")
    elif pizza == "Pepperoni":
        image = Image.open("pepperonipizza.jpg")
    elif pizza == "Veggie":
        image = Image.open("pizza.jpg")
    elif pizza == "BBQ Chicken":
        image = Image.open("bbqchicken.jpg")
    elif pizza == "Hawaiian":
        image = Image.open("hawaiian.jpg")

    image = ImageTk.PhotoImage(image)
    image_label.config(image=image)      
    msg = f"Order placed!\n\nUsername: {user}\nPizza: {pizza}\nSize: {size}\nQuantity: {qty}"
    messagebox.showinfo("Order Confirmation", msg)
image_label = Label(GUI)
image_label.place(x = 400, y = 200)

GUI.config(background="pink")
GUI.title("Pizza Order Form")
GUI.geometry("600x500")

username_label = Label(GUI, text="Username", bg="pink", fg="black", font=("Arial", 10, "bold"))
username_label.place(x=20, y=20)
username_entry = Entry(GUI, width=30)
username_entry.place(x=150, y=20)

password_label = Label(GUI, text="Password", bg="pink", fg="black", font=("Arial", 10, "bold"))
password_label.place(x=20, y=60)
password_entry = Entry(GUI, width=30)
password_entry.place(x=150, y=60)

pizza_label = Label(GUI, text="Choose your Pizza: Margherita, Pepperoni, Veggie, BBQ Chicken, Hawaiian", 
                    bg="pink", fg="black", font=("Arial", 10, "bold"))
pizza_label.place(x=20, y=110)
pizza_spinbox = Spinbox(GUI, values=("Margherita", "Pepperoni", "Veggie", "BBQ Chicken", "Hawaiian"), width=30)
pizza_spinbox.place(x=20, y=140)

size_label = Label(GUI, text="Choose Size: Small, Medium, Large", 
                   bg="pink", fg="black", font=("Arial", 10, "bold"))
size_label.place(x=20, y=180)
size_spinbox = Spinbox(GUI, values=("Small", "Medium", "Large"), width=30)
size_spinbox.place(x=20, y=210)

qty_label = Label(GUI, text="Quantity (1–10)", 
                  bg="pink", fg="black", font=("Arial", 10, "bold"))
qty_label.place(x=20, y=250)
qty_spinbox = Spinbox(GUI, from_=1, to=10, width=10)
qty_spinbox.place(x=20, y=280)

submit_btn = Button(GUI, text="Submit Order", bg="white", fg="black", font=("Arial", 10, "bold"), command=submit_order)
submit_btn.place(x=230, y=350)

GUI.mainloop()
