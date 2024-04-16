create_physician_table = """
create table Physicians(
Employee_ID int primary key unique,
Name varchar(100) not null,
Position varchar(100) not null,
SSN varchar(11) unique
);
"""

create_department_table = """
create table Departments(
Department_ID varchar(10) primary key unique,
Name varchar(70) not null,
Department_Head_ID int unique
);
"""

create_patient_table = """
create table Patients(
SSN varchar(11) primary key unique,
Name varchar(100) not null,
Address varchar(100) not null,
Phone_Number varchar(12) not null, 
Insurance_ID varchar(30) not null,
Attending_Physician_ID int unique
);
"""

create_nurse_table = """
create table Nurses(
Employee_ID int primary key unique,
Name varchar(100) not null,
Position varchar(40) not null,
Registered boolean,
SSN varchar(11) unique
);
"""

create_appointment_table = """
create table Appointments(
Appointment_ID int primary key unique,
Patient_SSN varchar(11) unique,
Prep_Nurse_ID int unique,
Attending_Physician_ID int unique,
Start_Date_Time datetime,
End_Date_Time datetime,
Examination_Room int not null
);
"""

create_procedure_table = """
create table Procedures(
Code int primary key unique,
Name varchar(100) not null,
Cost int not null
);
"""