import mysql.connector
import tkinter as tk
from tkinter import messagebox
import smtplib#(Simple Mail Transfer Protocol library
from email.mime.text import MIMEText
from tkinter import simpledialog
BG_COLOR = "#FFD1DC"  # Powder Pink
FONT_COLOR = "#A569BD" # Lilac
BUTTON_BG_COLOR = "#E0BBE4" # Light Lilac
ACCENT_BUTTON_COLOR = "#C70039"#  darker pink
def AdminGUI(adminwindow,adminName):
   #dminwindow=tk.Tk()
    adminwindow.title("ADMIN")
    adminwindow.geometry("600x600")
    adminwindow.config(bg=BG_COLOR)
    adminwindow.columnconfigure(0,weight=0)
    adminwindow.columnconfigure(1,weight=1)
    tk.Label(adminwindow,text="ADMIN_DASHBOARD",font=("Arial", 30, "bold"),bg=BG_COLOR,fg=ACCENT_BUTTON_COLOR).grid(column=0,row=1,columnspan=2,padx=20,pady=20,sticky='ew')
    tk.Button(adminwindow,text="Leave Requests",command=lambda:LeaveRequest(adminName),font=("Arial", 13, "bold"), bg=ACCENT_BUTTON_COLOR, fg="white") .grid(row=13, column=0, columnspan=2,padx=20,pady=20,sticky='ew')
    tk.Button(adminwindow,text="History",command=History,font=("Arial", 13, "bold"), bg=ACCENT_BUTTON_COLOR, fg="white") .grid(row=15,column=0, columnspan=2,padx=20,pady=20,sticky='ew')
    tk.Button(adminwindow,text="Log Out",command=lambda: LogOut(adminwindow),font=("Arial", 13, "bold"), bg=ACCENT_BUTTON_COLOR, fg="white") .grid(row=17, column=0, columnspan=2,padx=20,pady=20,sticky='ew')

    #adminwindow.mainloop()
def LeaveRequest(adminName):
    global LeavesShowWindow
    if 'LeavesShowWindow' in globals()and LeavesShowWindow.winfo_exists():
        LeavesShowWindow.lift()
        return 
    LeavesShowWindow=tk.Toplevel()
    LeavesShowWindow.title("LEAVE_SHOW_WINDOW")
    LeavesShowWindow.geometry("600x600")
    LeavesShowWindow.config(bg=BG_COLOR)
    tk.Label(LeavesShowWindow,text="ALL LEAVES REQUEST",bg=BG_COLOR,font=('Verdana',30,"bold")).grid(row=0,column=0,columnspan=2,padx=20,pady=20,sticky='n')

    canvas = tk.Canvas(LeavesShowWindow, bg=BG_COLOR)
    scrollbar = tk.Scrollbar(LeavesShowWindow, orient="vertical", command=canvas.yview)

    scrollable_frame = tk.Frame(canvas, bg=BG_COLOR)

    scrollable_frame.bind(
     "<Configure>",
     lambda e: canvas.configure(
        scrollregion=canvas.bbox("all")
     )
    )

    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)

    canvas.grid(row=0, column=0, sticky="nsew")
    scrollbar.grid(row=0, column=1, sticky="ns")
    LeavesShowWindow.grid_rowconfigure(0,weight=0)
    LeavesShowWindow.grid_rowconfigure(1, weight=1)
    LeavesShowWindow.grid_columnconfigure(0, weight=1)
    LeavesShowWindow.grid_columnconfigure(1, weight=0)

    
    try:
        connect=mysql.connector.connect(
        host="localhost",
        user="root",
        password="AEIN",
        database="leavemanagementsystem",
         )
        con=connect.cursor()
        query="SELECT id,name,fromDate,toDate,reason FROM employepanel where status='pending'"
        con.execute(query)
        rows=con.fetchall()
        
        if not rows:
            tk.Label(scrollable_frame, relief="sunken",text="No pending leave requests.", font=("Arial",15),bg=BG_COLOR,fg=FONT_COLOR).grid(row=2,column=0,pady=(0,10),padx=20,sticky='w')

        for idx,row in enumerate(rows):
         id,name,fromDate,toDate,reason=row
         frame=tk.Frame(scrollable_frame,bg=BG_COLOR,relief="groove")
         frame.grid(row=idx+3,column=0,pady=(0,10),padx=20,sticky='w')
         tk.Label(frame,text=f"Name:\t{name}",font=('Arial',15),bg=BG_COLOR,fg=FONT_COLOR).grid(row=1,column=0,pady=(0,10),padx=20,sticky='w')
         tk.Label(frame,text=f"From:\t{fromDate}",font=('Arial',15),bg=BG_COLOR,fg=FONT_COLOR).grid(row=2,column=0,pady=(0,10),padx=20,sticky='w')
         tk.Label(frame,text=f"To:\t{toDate}",font=('Arial',15),bg=BG_COLOR,fg=FONT_COLOR).grid(row=3,column=0,pady=(0,10),padx=20,sticky='w')
         tk.Label(frame,text=f"Reason:\t{reason}",font=('Arial',15),bg=BG_COLOR,fg=FONT_COLOR).grid(row=4,column=0,pady=(0,10),padx=20,sticky='w')
         btn_frame=tk.Frame(frame,bg=BG_COLOR,relief="groove")
         btn_frame.grid(row=5  ,pady=(10,0),padx=(5,50),sticky='ew')
         tk.Button(btn_frame,text="APPROVE" ,command=lambda id=id: APPROVE(id,LeavesShowWindow,adminName),font=("Arial", 13, "bold"), bg=ACCENT_BUTTON_COLOR, fg="white") .grid(row=4, column=0, columnspan=2,padx=20,pady=20,sticky='ew')
         tk.Button(btn_frame,text="REJECT" ,command=lambda id=id: REJECT(id,LeavesShowWindow,adminName),font=("Arial", 13, "bold"), bg=ACCENT_BUTTON_COLOR, fg="white") .grid(row=4, column=3, columnspan=2,padx=20,pady=20,sticky='ew')
        connect.close()
        tk.Button(scrollable_frame, text="Back to Admin Dashboard", command=LeavesShowWindow.destroy,font=("Arial", 13, "bold"), bg=ACCENT_BUTTON_COLOR, fg="white") .grid(row=15, column=0, columnspan=2,padx=20,pady=20,sticky='ew')
        
    except Exception as e:
        messagebox.showerror("General  Error", str(e))
emailAddress="puo341133@gmail.com"
emailPassward="elwf kqsg gbny dffa"    
def APPROVE(id,windowToRefresh,adminName):#parameter mawindowchange karn9ha
    try:
        connect=mysql.connector.connect(
        host="localhost",
        user="root",
        password="AEIN",
        database="leavemanagementsystem",
        )
        conn=connect.cursor()
        queryEmailAndName=("SELECT email,name FROM employepanel WHERE id=%s")
        conn.execute(queryEmailAndName,(id,))
        employeEmailName=conn.fetchone()
        employeEmail=None
        employeName=None
        if employeEmailName:
           employeEmail = employeEmailName[0]#bhai sahab galti hogai email nahi arahi employe panel ma email bas userinfo ka tablemarahiha jabhi email nhi ja rhi ha kbsey
           employeName  = employeEmailName[1]
        if not employeEmail:
           messagebox.showinfo("Error", f"Could not find email for employee ID {id}.")
           connect.close()
           return
    except Exception as err:
        messagebox.showerror("General Error",str(err))
    update_query = "UPDATE employepanel SET status='approved' ,ReviewBy=%s, ReviewAt=NOW() WHERE id=%s"
    conn.execute(update_query, (adminName,id,))
    connect.commit()
    connect.close()
    try:   
        subject="Leave Request Approved"
        body=(f"Dear {employeName}\n\n Your Request (Id{id}) has been APPROVED  \n\nRegards,\nAdmin Team")
        msg=MIMEText(body)
        msg['Subject']=subject
        msg['From']=emailAddress
        msg['To']=employeEmail     
        with smtplib.SMTP_SSL('smtp.gmail.com',465)as emailGo:
            emailGo.login(emailAddress,emailPassward)
            emailGo.sendmail(emailAddress,employeEmail,msg.as_string()) 
        print(f"Approval email sent to {employeEmail}") # Console par confirmation
        refresh_leave_requests_display(windowToRefresh,adminName)
    except Exception as email_e:
            messagebox.showerror("Email Error", f"Failed to send approval email to {employeEmail}: {email_e}")
            print(f"Email sending failed: {email_e}")
    except mysql.connector.Error as db_error:
        messagebox.showerror("Database Error", f"Database operation failed: {db_error}")
        print(f"Database error: {db_error}") # Console par error
    except Exception as e:
        messagebox.showerror("General Error", str(e))
        print(f"An unexpected error occurred: {e}") 
def refresh_leave_requests_display(parent_window,adminName):
    # Clear all widgets except potentially the 'Back' button if it's static
    # Or better, clear a specific scrollable frame where requests are packed.
    for widget in parent_window.winfo_children():
        # Thoda safer destruction: Check if it's not the back button
        if isinstance(widget, tk.Button) and widget.cget("text") == "Back to Admin Dashboard":
            continue # Don't destroy the back button
        widget.destroy()  
    LeaveRequest(adminName) 
    
def REJECT(id, window_to_refresh,adminName):
    try:
        connects=mysql.connector.connect(
        host="localhost",
        user="root",
        password="AEIN",
        database="leavemanagementsystem"
        )
        conns=connects.cursor()
        query="Select email,name from employepanel where id=%s"
        conns.execute(query,(id,))
        emplyeData=conns.fetchone()#yahan fetch all likha ha  jab ka approve ma fetch one dono i email or name ley kar attey han 
        emplyeEmail=None
        emplyeName=None
        if emplyeData:
          emplyeEmail=emplyeData[0]
          emplyeName=emplyeData[1]
        if not emplyeEmail:
          messagebox.showerror("ERROR","Could not find email for employee id{id}.")
          return
        reason = simpledialog.askstring("Rejection Reason", "Please enter the reason for rejection:")
        if not reason:
         messagebox.showwarning("Input Needed", "Rejection reason is required.")
         return
         
    
    except Exception as err:
          messagebox.showerror("General Error",str(err))
    query="update employepanel set status='rejected',ReviewBy=%s, ReviewAt=NOW() where id=%s"
    conns.execute(query,(adminName,id,))
    connects.commit()
    
    
 #for eamil 
    try:
        subject="Leave Request Reject"
        body = f"Dear {emplyeName}\n\n Your Request (Id{id}) has been 'REJECTED'\n Reason:{reason} \n\nRegards,\nAdmin Team"
        msg=MIMEText(body)
        msg['Subject']=subject
        msg['From']=emailAddress
        msg['To']=emplyeEmail
        with smtplib.SMTP_SSL("smtp.gmail.com",465) as emailGO:
            emailGO.login(emailAddress,emailPassward)
            emailGO.send_message(msg)
        print(f"Reject email sent to {emplyeEmail}") #  ye Console par aey ga sirf confirmation ka liyan
        refresh_leave_requests_display(window_to_refresh,adminName)
    except Exception as email_e:
            messagebox.showerror("Email Error", f"Failed to send approval email to {emplyeEmail}: {email_e}")
            print(f"Email sending failed: {email_e}")
    except mysql.connector.Error as db_error:
        messagebox.showerror("Database Error", f"Database operation failed: {db_error}")
        print(f"Database error: {db_error}") # Console par error
    except Exception as e:
        messagebox.showerror("General Error", str(e))
        print(f"An unexpected error occurred: {e}") 
    finally:
          if 'conns' in locals() and conns:
            conns.close()
          if 'connects' in locals() and connects:
             connects.close()
    
def refresh_leave_requests_display(parent_window,adminName):
        for widget in parent_window.winfo_children():#yahnasari jitni bhi request han woh referedhs ho kar aeyngin 
        # Thoda safer destruction: Check if it's not the back button
         if isinstance(widget, tk.Button) and widget.cget("text") == "Back to Admin Dashboard":
            continue # Don't destroy the back button
        widget.destroy()  
        LeaveRequest(adminName) 
        
def History():
    HistoryWindow=tk.Toplevel()
    HistoryWindow.title("LEAVE ACTION HISTORY")
    HistoryWindow.geometry("400x600")
    HistoryWindow.config(bg=BG_COLOR)
    tk.Label(HistoryWindow,text="HISTORY",bg=BG_COLOR,font=('Verdana',30,"bold")).grid(row=0,column=0,columnspan=2,padx=20,pady=20,sticky='n')

    canvas = tk.Canvas(HistoryWindow, bg=BG_COLOR)
    scrollbar = tk.Scrollbar(HistoryWindow, orient="vertical", command=canvas.yview)
    canvas.grid(row=1, column=0, sticky="nsew")
    scrollbar.grid(row=1, column=1, sticky="ns")
    scrollable_frame = tk.Frame(canvas, bg=BG_COLOR)

    scrollable_frame.bind(
     "<Configure>",
     lambda e: canvas.configure(
        scrollregion=canvas.bbox("all")
     )
    )

    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)

    canvas.grid(row=1, column=0, sticky="nsew")
    scrollbar.grid(row=1, column=1, sticky="ns")
    HistoryWindow.grid_rowconfigure(0, weight=0)
    HistoryWindow.grid_rowconfigure(1, weight=1)
    HistoryWindow.grid_columnconfigure(0, weight=1)
    HistoryWindow.grid_columnconfigure(1, weight=0)

    try:
        connects=mysql.connector.connect(
            host="localhost",
            user="root",
            password="AEIN",
            database="leavemanagementsystem",
        )
        conn=connects.cursor()
        query="select name,status,ReviewBy,ReviewAt From employepanel where status In('approved','rejected')"
        conn.execute(query)
        rows=conn.fetchall()
        rowgap=0
        if not rows:
            tk.Label(scrollable_frame,text="No approve / reject record",font=('Arial',20),bg=BG_COLOR,fg=FONT_COLOR).grid(row=3,column=0,pady=(0,10),padx=20,sticky='w')

        else:
            for idx,row in enumerate(rows):
                name = row[0]
                status = row[1]
                review_by = row[2]
                review_at = row[3]
                tk.Label(scrollable_frame,text=f"Name:\t{name},\tStatus:\t{status},\tReviewBy:\t{review_by}, \tReviewAt:\t{review_at}",font=('Arial',15),bg=BG_COLOR,fg=FONT_COLOR).grid(row=idx+3,column=0,pady=(0,10),padx=20,sticky='w')
                rowgap+=1
        connects.close() 
    except Exception as err:
            messagebox.showerror("ERROR", str(err))
    tk.Button(scrollable_frame, text="Back to Admin Dashboard", command=HistoryWindow.destroy,font=("Arial", 13, "bold"), bg=ACCENT_BUTTON_COLOR, fg="white") .pack(padx=20,pady=20,sticky='ew')
    rowgap+=1

def LogOut(parent_root):
    try:
        if LeavesShowWindow.winfo_exists():
            LeavesShowWindow.destroy()
    except NameError:
        pass
    try:
        parent_root.destroy()  # 👈 ye line admin panel window band karegi
    except:
        pass
    try:
        # Show the hidden root window again
        tk._default_root.deiconify()
    except:
        pass

    messagebox.showinfo("Log Out", "You have been successfully logged out.")
    #tk._default_root.deiconify()

if __name__ == "__main__":
     root = tk.Tk() # Main Tkinter window
     root.withdraw() # Hide the root window if you only want Toplevels
     AdminGUI(root,"AdminNAme")
     root.mainloop()
    
    
    
    
    
    