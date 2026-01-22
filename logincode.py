import tkinter as tk
import mysql.connector
from tkinter import messagebox
from employe import EmployeeGUI
from Admin import AdminGUI
entry_Lemail=None
entry_Lpassword=None
LoginWindow=None
BG_COLOR = "#FFD1DC"  # Powder Pink
FONT_COLOR = "#A569BD" # Lilac
BUTTON_BG_COLOR = "#E0BBE4" # Light Lilac
ACCENT_BUTTON_COLOR = "#C70039"#  darker pink

def login():
 #root = tk.Tk()
# root.withdraw()  # Hide the main root window
 global entry_Lemail,entry_Lpassword
 Lemail=entry_Lemail.get()
 Lpassword=entry_Lpassword.get()
 if Lemail=="" or Lpassword=="":
    messagebox.showerror("Error" ,"please fill all fields")
    return
 else:
        try:
          connect=mysql.connector.connect(
              host="localhost",
              user="root",
              password="AEIN",
              database="leavemanagementsystem",
              
             )
          con=connect.cursor()
          query="SELECT * FROM table1userinfo WHERE email=%s and passward=%s"
          con.execute(query,(Lemail,Lpassword))
          row=con.fetchone()#ye find karey ga or row ma save hoga agar nahi mila to none or hum else ma none use karleyn geyn
          if row:
                messagebox.showinfo("Welcome",f"Welcome  {row[1]}\n Role {row[4]}")
                LoginWindow.destroy() 
                if row[4].lower() == "admin":
                    AdminGUI(tk.Tk(),adminName=row[1])#idhar argument dalan ha jo adminGUI ma dala tha woh daldon yahan buddy  is tanha: adminwindow
                    

                elif row[4].lower() == "employe":
                    EmployeeGUI(user_email=Lemail, user_name=row[1])  # EmployeeGUI already creates its own Tk()

                
                else:
                    messagebox.showerror("Error", "Unknown role")
          else:
                messagebox.showerror("Error","Invalid Email or Password")
          con.close()
        except  Exception as e:
            messagebox.showerror("Data base Error",str(e))    
        finally: 
            if connect in locals() and connect .is_connected:#local ek built in functionha check kar rahaha ka  connect varriable jis ney my sql connectkara ha ha ya nahi is tanha (is connetcted check kararaha ye connect ha ya nahi)
             connect.close()
             
                            
              
def loginGUI():
    global entry_Lemail,entry_Lpassword,LoginWindow
    LoginWindow=tk.Tk()
    LoginWindow.geometry("600x600")
    LoginWindow.title("USER LOGIN")
    LoginWindow.config(bg=BG_COLOR)
    LoginWindow.columnconfigure(0,weight=1)
    LoginWindow.columnconfigure(1,weight=1)
    tk.Label(LoginWindow,text="LOGIN TO AEIN LEAVE MANAGEMENT SYSTEM" , font=('verdana',30,"bold"),bg=BG_COLOR,fg=ACCENT_BUTTON_COLOR).grid(column=0,row=0,columnspan=2,padx=20,pady=20,sticky='ew')
    tk.Label(LoginWindow,text="Email",font=('Arial',15),bg=BG_COLOR,fg=FONT_COLOR).grid(row=1,column=0,pady=(0,10), padx=20, sticky="w")
    entry_Lemail=tk.Entry(LoginWindow,font=('Arial',15))
    entry_Lemail.grid(row=1 ,column=1 ,pady=(10,0),padx=(5,50),sticky='ew')
    tk.Label(LoginWindow,text="Password",font=('Arial',15),bg=BG_COLOR,fg=FONT_COLOR).grid(row=2,column=0,pady=(0,10), padx=20, sticky="w")
    entry_Lpassword=tk.Entry(LoginWindow,show="*",font=('Arial',15))
    entry_Lpassword.grid(row=2 ,column=1 ,pady=(10,0),padx=(5,50),sticky='ew')
    tk.Button(LoginWindow,text="LOGIN" ,command=login,font=("Arial", 13, "bold"), bg=ACCENT_BUTTON_COLOR, fg="white").grid(row=11, column=0, columnspan=2,padx=20,pady=20,sticky='ew')

    
    LoginWindow.mainloop()
if __name__ == "__main__":
    loginGUI()