Leave Management System (Python + SQLite)
Project Overview
The Leave Management System is a command-line application developed using Python and SQLite. It allows employees to apply for leave, view leave status, check leave balances, and cancel pending leave requests. An administrator can approve or reject leave applications, manage leave records, and generate reports.
This project demonstrates the use of Python programming, SQLite database operations, functions, loops, conditional statements, exception handling, and SQL queries.
________________________________________________________________________________
Database Design
The project contains three tables:
1. Users
Stores login credentials and user roles.
Column	Description
Id	User ID (Primary Key)
Username	Login username
Password	User password
Role	ADMIN / EMPLOYEE
________________________________________
2. Employee
Stores employee details and leave balances.
Column	Description
Emp_Id	Employee ID (Primary Key)
User_id	References Users table(Foreign key)
Name	Employee Name
Dept	Department
Salary	Monthly Salary
CLbal	Casual Leave Balance
ELbal	Earned Leave Balance
MLbal	Medical Leave Balance
Lossofpay	Salary deducted due to excess leave
Gross_Salary	Salary after deduction
________________________________________
3. Leaverequests
Stores leave applications submitted by employees.
Column	Description
Leave_id	Leave Request ID
Emp_id	Employee ID (Foreignkey)(  Reference Employee table)
Leavetype	CL / EL / ML
From_Date	Leave Start Date
To_Date	Leave End Date
Reason	Reason for Leave
Status	PENDING / APPROVED / REJECTED
________________________________________
Features
Employee
•	Register as a new employee
•	Apply for Casual Leave (CL)/ Earned Leave (EL)/ Medical Leave (ML)
•	View leave application status
•	View available leave balance
•	Cancel pending leave requests
•	Logout
________________________________________
Administrator

•	View all pending leave requests
•	Approve leave requests
•	Reject leave requests
•	update leave balances
•	Deduct salary when leave exceeds available balance
•	View complete leave summary report
•	Logout
________________________________________
•	Leave requests are initially marked as PENDING.
•	New employees registered will have Casual Leave 12 days,Earned Leave 30 Days,Medical leave 15 days
•	Only the administrator can approve or reject leave requests.
•	Approved leave reduces the employee’s leave balance.
•	If requested leave exceeds available balance, the remaining days are treated as Loss of Pay (LOP) and the gross salary is reduced.
•	Employees can cancel only PENDING leave requests.
________________________________________
Project Workflow
1.	User opens the application.
2.	Register or Login.
3.	Employee or Admin dashboard is displayed based on the user’s role.
4.	Employee performs leave-related operations.
5.	Administrator reviews and updates leave requests.
6.	Database is updated automatically.
________________________________________
Input Validation
The project validates:
•	Unique usernames
•	Strong passwords
•	Valid department selection
•	Valid leave type
•	Date format (YYYY-MM-DD)
•	End date should not be earlier than start date
•	Numeric menu choices


Sample Admin Credentials
Username: Admin
Password: Admin@123

Sample Employee Credentials
Username: hema
Password: hema@123


