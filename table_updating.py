# Update the cost of the last procedure to the price of $77,888
procedure_table_update = "update Procedures set Cost = 77888 where Code = 451"

# Update the second to last patient to have a phone number of 547-878-9922
patient_table_update = "update Patients set Phone_Number = '547-878-9922' where SSN = '653-41-4156'"

# Update the last appointment to take place in room 211
appointment_table_update = "update Appointments set Examination_Room = 211 where Appointment_ID = 24041001"