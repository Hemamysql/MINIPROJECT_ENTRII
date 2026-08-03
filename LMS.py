#LEAVE MANAGEMENT SYSTEM 
import sqlite3
from datetime import datetime
#CREATION OD TABLES
conn=sqlite3.connect("leave.db")
cursor=conn.cursor()
cursor.execute('''
                CREATE TABLE IF NOT EXISTS Users
                (Id INTEGER PRIMARY KEY AUTOINCREMENT,
                Username VARCHAR(20) UNIQUE,
                Password VARCHAR(20),
                Role  TEXT
                )


''')
cursor.execute('''
                CREATE TABLE IF NOT EXISTS Employee
                (Emp_Id INTEGER PRIMARY KEY AUTOINCREMENT,
                User_id INTEGER,
                Dept VARCHAR(20),
                Name VARCHAR(20),
                Salary INTEGER,
                CLbal INTEGER,
                ELbal INTEGER,
                MLbal INTEGER,
                Lossofpay INTEGER,
                Gross_Salary INTEGER,
                FOREIGN KEY(User_id) REFERENCES Users(id) 
                )

''')
cursor.execute('''CREATE TABLE IF NOT EXISTS Leaverequests
              (Leave_id INTEGER PRIMARY KEY AUTOINCREMENT,
               Emp_id INTEGER,
               Leavetype TEXT,
               FROM_Date TEXT,
               To_Date TEXT,
               Reason TEXT,
               Status TEXT,
               FOREIGN KEY(Emp_id) REFERENCES Employee (Emp_Id)
               )
''' )
print("TABLE CREATED SUCCESSFFULLY")


#ADDING DUMMY ENTRIES TO USERS TABLE AND EMPLOPYEE TABLE(QUERIES ARE COMMENTED AFTER ADDING DUMMY ENTRIES)
# cursor.execute('''
#                INSERT INTO Users
#                (Username,Password,Role)VALUES(?,?,?)''',("Admin","Admin@123","ADMIN")

#                )
# cursor.execute('''
#                INSERT INTO Users
#                (Username,Password,Role)VALUES(?,?,?)''',("Vedikavn","Vedika@123","EMPLOYEE")
#                )
# cursor.execute('''
#                INSERT INTO Users
#                (Username,Password,Role)VALUES(?,?,?)''',("karthik","karthi@123","EMPLOYEE")
#                )
# cursor.execute('''
#                INSERT INTO Users
#                (Username,Password,Role)VALUES(?,?,?)''',("hema","hema@123","EMPLOYEE")
#                )
# Lossofpay=0

# cursor.execute('''
#                INSERT INTO Employee(User_id,Name,Salary,Dept,CLbal,ELbal,MLbal,Lossofpay,Gross_Salary)VALUES(?,?,?,?,?,?,?,?,?)''',
#                ("2","VEDIKA","30000","HR","12","30","15","","30000")
#              )
# cursor.execute('''
#                INSERT INTO Employee(User_id,Name,Salary,Dept,CLbal,ELbal,MLbal,Lossofpay,Gross_Salary)VALUES(?,?,?,?,?,?,?,?,?)''',
#                ("3","KARTHK","33000","IT","8","21","10","","33000")
#              )
# cursor.execute('''
#                INSERT INTO Employee(User_id,Name,Salary,Dept,CLbal,ELbal,MLbal,Lossofpay,Gross_Salary)VALUES(?,?,?,?,?,?,?,?,?)''',
#                ("4","HEMA","35000","MR","10","20","5","","35000")
#              )

conn.commit()
conn.close()
#LOGIN FUNCTION
def login():
    conn=sqlite3.connect("leave.db")
    cursor=conn.cursor()
    print("WELCOM TO LEAVE APPLICATION PORTAL")
    print("\n" + "="*50)
    print("              LOGIN")
    print("="*50)
   
    username=input("Enter  user name:  ")
    password=input("Enter Password: ")
    cursor.execute('''SELECT Id,Role FROM Users WHERE 
                   Username=? AND Password=?''',(username,password)
                )   
    user=cursor.fetchone()
    if user:
        print("LOGIN SUCCESSFULL")

        return user[0],user[1]
    else:
        print("Enter Valid Credential")
        return
#REGISTERATION OF NEW USERS
def Register():
    conn=sqlite3.connect("leave.db")
    cursor=conn.cursor()
    Role="EMPLOYEE"
    CL=12
    EL=30
    ML=15
    
    print("Welcome to Leave Management System")
    print("\n" + "="*50)
    print("        USER REGISTRATION")
    print("="*50)
    Employee_Name=input("Enter Full name of Employee:")

    print("Departments")
    print("1. HR")
    print("2. MR")
    print("3. IT")
    print("-"*50)
    
    while True:
        Dept_choice=input("Enter department choice:  ")

        if Dept_choice=="1":
            Dept_Name="HR"
            Salary=30000
            break
        elif Dept_choice=="2":
            Dept_Name="MR"
            Salary=33000
            break
        elif Dept_choice=="3":
            Dept_Name="IT"
            Salary=35000
            break
        
        else:
            print("Enter Valid Dept choice:Try again")
            
        
    Loss_of_pay=0
    GrossSalary=Salary-Loss_of_pay
    Username=input("Enter user name: ")
    cursor.execute("SELECT * FROM Users WHERE Username=?", (Username,))
    user = cursor.fetchone()

    if user:
        print("Username already exists.")
        conn.close()
        return
    while True:
        Password=input("Enter password: ")
        
        
        import re
        if (len(Password) >= 8 and
            re.search(r"[a-z]", Password) and
            re.search(r"[A-Z]", Password) and
            re.search(r"\d", Password) and
            re.search(r"[@#!$%^&*()]", Password)):
        
            
                cursor.execute('''INSERT INTO Users
                    (Username,Password,Role)VALUES(?,?,?)''',(Username,Password,Role))
                
        
                User_id=cursor.lastrowid
                cursor.execute('''
                    INSERT INTO Employee(User_id,Name,Salary,Dept,CLbal,ELbal,MLbal,Lossofpay,Gross_Salary)VALUES(?,?,?,?,?,?,?,?,?)''',
                (User_id,Employee_Name,Salary,Dept_Name,CL,EL,ML,Loss_of_pay,GrossSalary)
                            )
                print(" Registration completed successfully.")
                break
        
        else:
            print("Pl Use strong password:Try again")

    conn.commit()
    conn.close()
    
#  FUNCTION FOR GETTING EMPLOYEE ID FROM USER ID 
def get_emp_id(user_Id):
    conn=sqlite3.connect("leave.db")
    cursor=conn.cursor()
    cursor.execute('''
                   SELECT Emp_Id from Employee where User_id =?''',(user_Id,))
    emp=cursor.fetchone()
    
    if emp:
        return emp[0]
    else:
        return None

def apply(user_Id):
    conn=sqlite3.connect("leave.db")
    cursor=conn.cursor()
    print("\n" + "="*50)
    print("           APPLY LEAVE")
    print("="*50)

    print("Leave Types")
    print("1. CL - Casual Leave")
    print("2. EL - Earned Leave")
    print("3. ML - Medical Leave")
    print("-"*50)
    emp_id=get_emp_id(user_Id)
    STATUS="PENDING"
    LEAVETYPE=input("PL SELECT TYPE OF LEAVE : CL/EL/ML").upper()
    if LEAVETYPE=="CL"or LEAVETYPE=="EL" or LEAVETYPE=="ML":
        try:
            FROMDATE = input("Enter Start Date (YYYY-MM-DD): ")
            TODATE = input("Enter End Date (YYYY-MM-DD): ")

            start=datetime.strptime(FROMDATE, "%Y-%m-%d")
            end=datetime.strptime(TODATE, "%Y-%m-%d")

            if end < start:
                print("To Date cannot be earlier than From Date.")
                conn.close()
                return

        except ValueError:
            print("Please enter date in YYYY-MM-DD format.")
            conn.close()
            return
        Reason=input("enter reason:")

    
        cursor.execute('''INSERT INTO Leaverequests
                   (Emp_id,Leavetype,FROM_Date,To_Date,Reason,Status)VALUES(?,?,?,?,?,?)''',
                   (emp_id,LEAVETYPE,FROMDATE,TODATE,Reason,STATUS)
                
                    )
        conn.commit()
        LEAVEID=cursor.lastrowid

        print(f"LEAVE REQUESTED SUCCESSFULLY with id {LEAVEID}")
    else:
        print("ENTER VALID LEAVE TYPE")
conn.close()
#CALCULATION OF NUMBER OF LEAVES FROM FROM DATE AND TO DATE
def calculate_leave_days(from_date, to_date):
    start = datetime.strptime(from_date, "%Y-%m-%d")
    end = datetime.strptime(to_date, "%Y-%m-%d")

    return (end - start).days + 1
#FUNCTION FOR VIEWING THE CURRENT STATUS OF LEAVE OF THE LOGGED IN USER
def viewstatus(user_Id):
    conn=sqlite3.connect("leave.db")
    cursor=conn.cursor()
    emp_id=get_emp_id(user_Id)
    cursor.execute('''
                SELECT Name,Dept FROM Employee WHERE User_id=?''',(user_Id,)
                )
    employee=cursor.fetchone()
    print("**LEAVE STATUS SUMMARY **")
    print("NAME OF THE EMPLOYEE:",employee[0])
    print("Dept OF THE EMPLOYEE:",employee[1])
    print("\n" + "="*90)
    print("                         MY LEAVE STATUS")
    print("="*90)

    print(f"{'ID':<6}{'TYPE':<10}{'FROM':<15}{'TO':<15}{'REASON':<12}{'STATUS'}")
    print("*"*90)
    

    cursor.execute('''
                SELECT Leave_id,Leavetype,FROM_Date,To_Date,Reason,Status FROM Leaverequests WHERE Emp_id=?''',(emp_id,)
                )
    viewsts=cursor.fetchall()
    for i in viewsts:
        print(f"{i[0]:<6}{i[1]:<10}{i[2]:<15}{i[3]:<15}{i[4]:<15}{i[5]:<8}")
    conn.close()

#FUNCTION FOR VIEWING THE AVAILABLE LEAVE  BALANCE  FOR THE LOGGED IN USER         
def viewbalance(user_Id):
    conn=sqlite3.connect("leave.db")
    cursor=conn.cursor()
    print("\n" + "="*40)
    print("        LEAVE BALANCE")
    print("="*40)

    cursor.execute('''
                SELECT Name,Dept,CLbal,ELbal,MLbal FROM Employee WHERE User_id=?''',(user_Id,)
                )
    leave=cursor.fetchone()
    if leave:
        print("NAME OF THE EMPLOYEE:",leave[0])
        print("Dept OF THE EMPLOYEE:",leave[1])
        print("CL BALANCE:",leave[2])
        print("EL BALANCE:",leave[3])
        print("ML BALANCE:",leave[4])
    else:
        print("NO RECORDS FOUND")
    conn.close()

#FUNCTION FOR CANCELLATION OF PENDING LEAVE REQUESTS OF LOGGED IN USER
def cancel_leave(user_Id):
    conn=sqlite3.connect("leave.db")
    cursor=conn.cursor()
    emp_id=get_emp_id(user_Id)
    cursor.execute('''
                SELECT Leave_id,Leavetype,From_Date,To_Date FROM Leaverequests WHERE Emp_id=? and Status="PENDING"''',(emp_id,)
                )
    pending_leave = cursor.fetchall()

    if pending_leave:
        print("\nPending Leave Requests")
        print(f"{'ID':<6}{'TYPE':<10}{'FROM':<15}{'TO':<15}")
        leaveids=[]

        for leave in pending_leave:
            leaveids.append(leave[0])
            print(f"{leave[0]:<6}{leave[1]:<10}{leave[2]:<15}{leave[3]:<15}")
        
            
    else:
        print("No pending leave requests.")
        
        return
    try:
        leaveid=int(input("enter leave id to be deletd"))
    except ValueError:
            print("Enter only numeric values")
            
            return
    if leaveid not in leaveids:
        print("ENTER VALID ID-ONLY THOSE LEAVES WHICH ARE IN PENDING STATUS  CAN BE DELETED")
        
    else:
  
        ch=input("are yo sure TO DELETE REQUEST YES/NO: ")
    
        if ch.upper()==("YES"):
            cursor.execute('''DELETE FROM Leaverequests WHERE Leave_id=? AND Emp_id=?
                        ''', (leaveid, emp_id)
                          )

            print("Leave request deleted successfully")
            
            
        else:
             print("Leave_Request not deleted")
    conn.commit()
    conn.close()
 #FUNCTION FOR VIEWING ALL PENDING LEAVE IN ADMIN LOGIN   
def viewpending():
    conn=sqlite3.connect("leave.db")
    cursor=conn.cursor()
    print("\n" + "="*120)
    print("                    PENDING LEAVE REQUESTS")
    print("="*120)

    print(f"{'ID':<5}{'NAME':<15}{'DEPT':<10}{'TYPE':<8}{'FROM':<15}{'TO':<15}{'REASON':<10}{'STATUS'}")
    print("-"*120)
   
    cursor.execute('''
                    SELECT
                    L.Leave_id,
                    E.Name,
                    E.Dept,
                    L.Leavetype,
                    L.FROM_Date,
                    L.To_Date,
                    L.Reason,
                    L.Status
                    FROM Leaverequests L JOIN Employee E ON L.Emp_id = E.Emp_Id
                    WHERE L.Status = "PENDING"
                    ''')
    pending_leave = cursor.fetchall()

    if pending_leave:

        for leave in pending_leave:
           print(f"{leave[0]:<5}{leave[1]:<15}{leave[2]:<10}{leave[3]:<8}{leave[4]:<15}{leave[5]:<15}{leave[6]:<15}{leave[7]}")
     
        
    else:
        print("No pending leave requests.")
    
    return pending_leave
conn.close()
#FUNCTION FOR UPDATING THE LEAVE STATUS BY ADMIN
def updatestatus():
    conn = sqlite3.connect("leave.db")
    cursor = conn.cursor()
    try:
        leaveid = int(input("Enter Leave ID: "))
    except ValueError:
            print("Enter only numeric values")
            conn.close()
            return

   

    cursor.execute('''
        SELECT From_Date, To_Date, Leavetype, Emp_id
        FROM Leaverequests
        WHERE Leave_id=? and Status="PENDING"
    ''', (leaveid,))

    leave = cursor.fetchone()

    if leave is None:
        print("Invalid Leave ID")
        conn.close()
        return
    else:

        from_date = leave[0]
        to_date = leave[1]
        leavetype = leave[2]
        emp_id = leave[3]

        leave_days = calculate_leave_days(from_date, to_date)

    choice=input("WHETHER LEAVE IS APPROVED/REJECTED:CHOOSE A/R: ").upper()
    if choice=="A":
        if leavetype == "CL":
            cursor.execute('''
                        SELECT CLbal,Salary FROM Employee WHERE Emp_Id=?''', (emp_id,)
                           )
            data=cursor.fetchone()
            currentCL = data[0]
            currentsalary=data[1]

            if currentCL >= leave_days:     #CHECKING IF REQUESTED LEAVE DAYS IS LESS THAN THE AVAILABLE LEAVE BALANCE
                newCL = currentCL - leave_days#IF SUFFICIENT LEAVE BALANCE IS AVAILABLE ,LEAVE DAYS WILL BE SUBSTRACED FROM AVAILBLE BALANCE

                cursor.execute('''UPDATE Employee SET CLbal=? WHERE Emp_Id=?''', (newCL, emp_id)
                               )

            else:
                print("Insufficient CL balance:Salary will be deducted")#IF SUFFICIENT LEAVE BALANCE IS NOT AVAILABLE , SALARY WILL BE DEDUCTED ACCORDINGLY
                Dailysalary= currentsalary/30
                lop_days=leave_days-currentCL
                pay_loss=Dailysalary*lop_days#CALCULATION OF LOSS OF PAY 
                newCL=0

                Gross_Salary=currentsalary-pay_loss
                cursor.execute('''UPDATE Employee SET CLbal=?,Lossofpay=?,
                                 Gross_Salary=? WHERE Emp_Id=?''', (newCL,pay_loss, Gross_Salary,emp_id)
                               )
        
            cursor.execute('''UPDATE Leaverequests SET Status="APPROVED" WHERE Leave_id=?''', (leaveid,))
            print("LEAVE APPROVED")
            
            print("Salary deducted:",pay_loss)
    
            
        elif leavetype=="EL":
            cursor.execute('''
                        SELECT ELbal,Salary FROM Employee WHERE Emp_Id=?''', (emp_id,)
                           )
            data=cursor.fetchone()
            currentEL = data[0]
            currentsalary=data[1]

            if currentEL >= leave_days:
                newEL = currentEL - leave_days

                cursor.execute('''UPDATE Employee SET ELbal=? WHERE Emp_Id=?''', (newEL, emp_id)
                               )
                

            else:
                print("Insufficient EL balance:Salary will be deducted")
                Dailysalary= currentsalary/30
                lop_days=leave_days-currentEL
                pay_loss=Dailysalary*lop_days
                newEL=0

                Gross_Salary=currentsalary-pay_loss
                cursor.execute('''UPDATE Employee SET ELbal=?,Lossofpay=?,
                                 Gross_Salary=? WHERE Emp_Id=?''', (newEL,pay_loss, Gross_Salary,emp_id)
                               )
        
            cursor.execute('''UPDATE Leaverequests SET Status="APPROVED" WHERE Leave_id=?''', (leaveid,))
            print("LEAVE APPROVED")
            print("Salary deducted:",pay_loss)
        elif leavetype=="ML":
            cursor.execute('''
                        SELECT MLbal,Salary FROM Employee WHERE Emp_Id=?''', (emp_id,)
                           )
            data=cursor.fetchone()
            currentML = data[0]
            currentsalary=data[1]

            if currentML >= leave_days:
                newML = currentML - leave_days

                cursor.execute('''UPDATE Employee SET MLbal=? WHERE Emp_Id=?''', (newML, emp_id)
                               )

            else:
                print("Insufficient ML balance:Salary will be deducted")
                Dailysalary= currentsalary/30
                lop_days=leave_days-currentML
                pay_loss=Dailysalary*lop_days
                newML=0

                Gross_Salary=currentsalary-pay_loss
                cursor.execute('''UPDATE Employee SET MLbal=?,Lossofpay=?,
                                 Gross_Salary=? WHERE Emp_Id=?''', (newML,pay_loss, Gross_Salary,emp_id)
                               )
        
            cursor.execute('''UPDATE Leaverequests SET Status="APPROVED" WHERE Leave_id=?''', (leaveid,))
            print("LEAVE APPROVED")
            print("Salary deducted:",pay_loss)
    elif choice == "R":
            cursor.execute('''UPDATE Leaverequests SET Status="REJECTED" WHERE Leave_id=?''', (leaveid,))

            print("Leave Rejected")
    else:
            print("Enter A or R")
    conn.commit()
    conn.close()
#FUNCTION FOR VIEWING LEAVE SUMMARY REPORT 
def leave_report():
    conn=sqlite3.connect("leave.db")
    cursor=conn.cursor()
    print("\n" + "="*125)
    print("                        LEAVE SUMMARY REPORT")
    print("="*125)

    print(f"{'ID':<5}{'EMPLOYEE':<15}{'DEPT':<8}{'TYPE':<8}{'FROM':<15}{'TO':<15}{'STATUS':<12}{'REASON'}")
    print("-"*125)
   
    cursor.execute('''
                    SELECT
                    L.Leave_id,
                    E.Name,
                    E.Dept,
                    L.Leavetype,
                    L.FROM_Date,
                    L.To_Date,
                    L.Reason,
                    L.Status
                    FROM Leaverequests L JOIN Employee E ON L.Emp_id = E.Emp_Id
                    
                    ''')
    report= cursor.fetchall()

    if report:
        for i in report:
           print(f"{i[0]:<5}{i[1]:<15}{i[2]:<8}{i[3]:<8}{i[4]:<15}{i[5]:<15}{i[6]:<14}{i[7]}")
     
        
    else:
        print("No  leave requests.")
    



def admin():
    while True:
        print("\n" + "="*50)
        print("            ADMIN DASHBOARD")
        print("="*50)
        print("1. View Pending Leave Requests")
        print("2. Approve / Reject Leave")
        print("3. Leave Summary Report")
        print("4. Logout")
        print("-"*50)
        try:
            Ch=int(input("Enter your choice: "))
            if Ch==1:
                viewpending()
            elif Ch==2:
                updatestatus()
            elif Ch==3:
                leave_report()
            elif Ch==4:
                print("logging out..........")
                break
            else:
                print("Enter Valid Choice")
        except ValueError:
            print("PL ENTER NUMERIC VALUES")
            
def employee(user_Id):

    while True:
        
        print("\n" + "="*50)
        print("\n\n*****EMPLOYEE DASHBOARD******")
        print("="*50)
        print("1. Apply Leave")
        print("2. View Leave Status")
        print("3. View Leave Balance")
        print("4. Cancel Pending Leave")
        print("5. Logout")
        print("-"*50)
        try:
            Ch=int(input("Enter your choice: "))
            if Ch==1:
                apply(user_Id)
            elif Ch==2:
                viewstatus(user_Id)
            elif Ch==3:
                viewbalance(user_Id)
            elif Ch==4:
                cancel_leave(user_Id)
            elif Ch==5:
                print("logging out..........")
                break
            else:
                print("Enter valid choice")
                
        except ValueError:
            print("Enter numeric values")
            
conn.close()
        
def main():
    while True:
        print("\n" + "="*50)
        print("        LEAVE MANAGEMENT SYSTEM")
        print("="*50)
        print("1. Register")
        print("2. Login")
        print("3. Exit")
        print("-"*50)
        ch=input("Enter your choice :") 
        if ch=="1":
            Register()
        elif ch=="2":
            print("login")
            result=login()
            
            if result:
                user_Id=result[0]
                Role=result[1]
                if Role=="ADMIN":
                    print("WELCOME ADMIN")
                    admin()
                else:
                    print("WELOCME TO LEAVE APPLICATION SYSTEM")
                    employee(user_Id)
        elif ch==3:
                print("logging out..........")
                break
        else :
            print("ENTER VALID CHOICE")
            

conn.close()
main()