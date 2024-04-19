# Delete the last patient in the Patients table.
delete_patient = "delete from Patients where SSN = '942-25-3442'"

# Remove the third appointment from the appointments table. There was a cancellation.
delete_appointment = "delete from Appointments where Appointment_ID = 24021914"