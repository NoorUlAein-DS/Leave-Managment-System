import tkinter as tk
from tkinter import messagebox
import mysql.connector
from logincode import loginGUI
#colors
BG_COLOR = "#FFD1DC"  # Powder Pink
FONT_COLOR = "#A569BD" # Lilac
BUTTON_BG_COLOR = "#E0BBE4" # Light Lilac
ACCENT_BUTTON_COLOR = "#C70039"#  darker pink

root=tk.Tk()
root.title("Registration or sign up")
root.geometry("600x600")
root.configure(bg=BG_COLOR)
root.columnconfigure(0,weight=0)
root.columnconfigure(1,weight=1)
var_role=tk.StringVar()
var_role.set("employe")



# Function
def users():
    selected = var_role.get()
    print("Selected Role:", selected)




def user():
    global var_role
    name = entry_name.get()
    email = entry_email.get()
    designation = entry_designation.get()
    var_role=var_role.get()#by defaulr ma yahan employee ha jab user change karey ga to coe mabhi ho jey ga      
    passward= entry_passward.get()
    if name == "" or email == "" or designation == "" or var_role == "" or passward == "":
      messagebox.showerror("error","PLEASE FILL ALL FIELDS CAREFULLY")
    
      return
    try:
        con=mysql.connector.connect(
        host="localhost",
        user="root",
        password="AEIN",   
        database="leavemanagementsystem",
    )
        cursor = con.cursor()
        query = "INSERT INTO table1userinfo (userName, email, designation, role, passward) VALUES (%s, %s, %s, %s, %s)"
        values = (name, email, designation, var_role, passward)
        cursor.execute(query,values)
        con.commit()
        con.close()
        messagebox.showinfo("Success","User register successfully")
        root.destroy()
        loginGUI()
    
    except mysql.connector.Error as err:
         messagebox.showerror(" Data Base Error",str(err))
#MAin heading
tk.Label(root,text="AEIN_LEAVE MANGEMENT SYSTEM",font=('Verdana',20,"bold"),bg=BG_COLOR,fg=ACCENT_BUTTON_COLOR).grid(column=0,row=0,columnspan=2,padx=20,pady=20,sticky='ew')
#user name
tk.Label(root,text="Full Name :",font=('Arial',15),bg=BG_COLOR,fg=FONT_COLOR).grid(row=1,column=0,pady=(0,10), padx=20, sticky="w")
entry_name=tk.Entry(root,font=('Arial',15))
entry_name.grid(row=1 ,column=1 ,pady=(10,0),padx=(5,50),sticky='ew')
#email
tk.Label(root,text="Email :",font=('Arial',15),bg=BG_COLOR,fg=FONT_COLOR).grid(row=2,column=0,pady=(0,10),padx=20,sticky='w')
entry_email=tk.Entry(root,font=('Arial',15))
entry_email.grid(row=2,column=1,pady=(10,0),padx=(5,50),sticky='ew')
#designation
tk.Label(root,text="Designation :",font=('Arial',15),bg=BG_COLOR,fg=FONT_COLOR).grid(row=3,column=0,pady=(0,10),padx=20,sticky='w')
entry_designation=tk.Entry(root,font=('Arial',15))
entry_designation.grid(row=3 ,column=1 ,pady=(10,0),padx=(5,50),sticky='ew')
#Role
#tk.Label(root,text="Your Role").pack(pady=5)
#var_role=tk.StringVar(root)
#tk.OptionMenu(root,var_role,"employe","admin").pack()
tk.Label(root, text="Your Role :",font=('Arial',15),bg=BG_COLOR,fg=FONT_COLOR).grid(row=4,column=0,pady=(0,10),padx=20,sticky='w')
roles = ["employe", "admin"]
role_menu = tk.OptionMenu(root, var_role, *roles)
role_menu.config(font=("Arial", 11), bg=BUTTON_BG_COLOR, fg=FONT_COLOR)
role_menu["menu"].config(font=("Arial", 11), bg=BUTTON_BG_COLOR, fg=FONT_COLOR)
role_menu.grid(row=4 ,column=1 ,pady=(10,0),padx=(5,50),sticky='ew')
#passward
tk.Label(root,text="passward :",font=('Arial',15),bg=BG_COLOR,fg=FONT_COLOR).grid(row=10,column=0,pady=(0,10),padx=20,sticky='w')
entry_passward=tk.Entry(root,show="*",font=('Arial',15)) 
entry_passward.grid(row=10 ,column=1 ,pady=(10,0),padx=(5,50),sticky='ew')
tk.Button(root,text="Register/sign up",command=user,font=("Arial", 13, "bold"), bg=ACCENT_BUTTON_COLOR, fg="white").grid(row=11, column=0, columnspan=2,padx=20,pady=20,sticky='ew')
tk.Button(root, text="Already Registered? Login", command=lambda: [root.destroy(), loginGUI()],font=("Arial", 13, "bold"), bg=ACCENT_BUTTON_COLOR, fg="white") .grid(row=13, column=0, columnspan=2,padx=20,pady=20,sticky='ew')
root.mainloop()  
