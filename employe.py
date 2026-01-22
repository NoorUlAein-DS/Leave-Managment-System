import tkinter as tk
import mysql.connector
from tkinter import messagebox
from datetime  import datetime 
from tkcalendar import DateEntry 
name_entry=None
dateFrom=None
dateTo=None
reason_entry=None
EmployeEmail=None
EmployeName=None
BG_COLOR = "#FFD1DC"  # Powder Pink
FONT_COLOR = "#A569BD" # Lilac
BUTTON_BG_COLOR = "#E0BBE4" # Light Lilac
ACCENT_BUTTON_COLOR = "#C70039"#  darker pink

def employeeForm():
    global name_entry,dateFrom,dateTo,reason_entry,EmployeEmail,EmployeName
    name=name_entry.get()
    dateFrom=dateFrom.get_date()
    dateTo=dateTo.get_date()
    reason=reason_entry.get()
    employeemail=EmployeEmail
    if name=="" or dateFrom is None or dateTo is None or reason=="" or not employeemail:
        messagebox.showerror("ERROR","Please fill all fields")
        return
    if dateFrom>dateTo:
        messagebox.showerror("Date Error", "From Date cannot be after To Date.")
        return
    else:
        try:
            connect=mysql.connector.connect(
                host="localhost",
                user="root",
                password="AEIN",
                database="leavemanagementsystem"
            )
            con=connect.cursor()
            query="INSERT INTO employepanel(name,fromDate,toDate,reason,email )VALUES (%s,%s,%s,%s,%s)"
            values=(name,dateFrom,dateTo,reason,employeemail)
            con.execute(query,values)
            connect.commit()
            con.close()
            messagebox.showinfo("Success", "Leave request submitted successfully!")
            EmployeeLeaveForm.destroy() 
            reason_entry.delete(0,tk.END)
            name_entry.delete(0,tk.END)
            #dateFrom.set_date(date.today())
            #dateTo.set_date(date.today())
            
        
        except mysql.connector.Error as err:
           messagebox.showerror("Database Error", f"Something went wrong:\n{err}")
def EmployeeGUI(user_email=None, user_name=None):
    
  global name_entry,dateFrom,dateTo,reason_entry,EmployeeLeaveForm,EmployeEmail,EmployeName
  EmployeEmail=user_email
  EmployeName=user_name
  EmployeeLeaveForm=tk.Tk()
  EmployeeLeaveForm.title("EmployeeLeaveForm")
  EmployeeLeaveForm.geometry("600x600")
  EmployeeLeaveForm.config(bg=BG_COLOR)
  EmployeeLeaveForm.columnconfigure(0,weight=0)
  EmployeeLeaveForm.columnconfigure(1,weight=1)
  tk.Label(EmployeeLeaveForm,text="EMPLOYEE_PANEL",font=('Verdana',20,"bold"),bg=BG_COLOR,fg=ACCENT_BUTTON_COLOR).grid(column=0,row=0,columnspan=2,padx=20,pady=20,sticky='ew')
  tk.Label(EmployeeLeaveForm,text="Name",font=('Arial',15),bg=BG_COLOR,fg=FONT_COLOR).grid(row=1,column=0,pady=(0,10), padx=20, sticky="w")
  name_entry=tk.Entry(EmployeeLeaveForm,font=('Arial',15))
  name_entry.grid(row=1 ,column=1 ,pady=(10,0),padx=(5,50),sticky='ew')
  tk.Label(EmployeeLeaveForm,text="From Date",font=('Arial',15),bg=BG_COLOR,fg=FONT_COLOR).grid(row=2,column=0,pady=(0,10), padx=20, sticky="w")
  dateFrom=DateEntry(EmployeeLeaveForm,font=('Arial',15))
  dateFrom.grid(row=2 ,column=1 ,pady=(10,0),padx=(5,50),sticky='ew')
  tk.Label(EmployeeLeaveForm,text="To Date",font=('Arial',15),bg=BG_COLOR,fg=FONT_COLOR).grid(row=3,column=0,pady=(0,10), padx=20, sticky="w")
  dateTo=DateEntry(EmployeeLeaveForm,font=('Arial',15))
  dateTo.grid(row=3 ,column=1 ,pady=(10,0),padx=(5,50),sticky='ew')
  tk.Label(EmployeeLeaveForm,text="Reason",font=('Arial',15),bg=BG_COLOR,fg=FONT_COLOR).grid(row=4,column=0,pady=(0,10), padx=20, sticky="w")
  reason_entry=tk.Entry(EmployeeLeaveForm,font=('Arial',15)) 
  reason_entry.grid(row=4 ,column=1 ,pady=(10,0),padx=(5,50),sticky='ew')
  submit_btn = tk.Button(EmployeeLeaveForm, text="Submit", command=employeeForm,font=("Arial", 13, "bold"), bg=ACCENT_BUTTON_COLOR, fg="white").grid(row=11, column=0, columnspan=2,padx=20,pady=20,sticky='ew')
  EmployeeLeaveForm.mainloop()
    
        
    
    