#OASIS INFOBYTE INTERNSHIP
#PYTHON PROGRAMMING - TASK 1
#P R Adarsh

import tkinter as tk
from tkinter import messagebox
import csv
import matplotlib.pyplot as plt 


def calc_bmi():
    try:
        weight=float(txt_weight.get())
        height=float(txt_height.get())
        if weight<=0 or height<=0:
            messagebox.showerror("Error","Enter only valid values!")
            return
        bmi=round(weight/(height*height),2)
        if bmi<18.5:
            status="Underweight"
        elif bmi<25:
            status="Normal"
        elif bmi<30:
            status="Overweight"
        else:
            status="Obese"
        lbl_result.config(text=f"BMI: {bmi}\nStatus: {status}")
        save_data(bmi,status)
    except:
        messagebox.showerror("Error","Enter numbers only!")
        

def save_data(bmi,status):
    with open("bmi_data.csv","a",newline="") as file:
        csv.writer(file).writerow([bmi,status])
        

def show_graph():
    bmi_list=[]
    try:
        with open("bmi_data.csv","r") as file:
            for row in csv.reader(file):
                bmi_list.append(float(row[0]))
        plt.plot(bmi_list)
        plt.xlabel("Entries")
        plt.ylabel("BMI Value")
        plt.title("BMI History")
        plt.show()
    except:
        messagebox.showinfo("Info","No data Available")
        
    
root=tk.Tk()
root.title("BMI Calculator")
root.geometry("300x300")

tk.Label(root,text="Weight (kg)").pack()
txt_weight=tk.Entry(root)
txt_weight.pack()

tk.Label(root,text="Height (m)").pack()
txt_height=tk.Entry(root)
txt_height.pack()

tk.Button(root,text="Calculate BMI", command=calc_bmi).pack(pady=5)
tk.Button(root,text="View BMI Graph",command=show_graph).pack(pady=5)

lbl_result=tk.Label(root,text="")
lbl_result.pack(pady=10)

root.mainloop()
