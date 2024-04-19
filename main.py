# Python/MySQL Project (Capstone Project 01): Cape Local Medical Center Database

import mysql.connector
from mysql.connector import Error

import create_database_query
import tables
import queries_to_populate_tables
import table_reading
import table_updating

def create_server_connection(host_name, user_name, user_password, db_name):
    connection = None
    try:
        connection = mysql.connector.connect(
            host = host_name,
            user = user_name,
            passwd = user_password,
            database = db_name
        )
        print("MySQL Database connection successful!!")
    except Error as err:
        print(f"Error {err}")

    return connection


def create_database(connection, query):
    cursor = connection.cursor()
    try:
        cursor.execute(query)
        print("Database Created Successfully!!")
    except Error as err:
        print(f"Error {err}")


def execute_query(connection, query):
    cursor = connection.cursor()
    try:
        cursor.execute(query)
        connection.commit()
        print("Query successful!")
    except Error as err:
        print(f"Error {err}")


def read_query(connection, query):
    cursor = connection.cursor()
    result = None
    try:
        cursor.execute(query)
        result = cursor.fetchall()
        return result
    except Error as err:
        print(f"Error {err}")


connection = create_server_connection("localhost", "root", "student", "Cape_Local_Medical_Center")

execute_query(connection, table_updating.procedure_table_update)
execute_query(connection, table_updating.patient_table_update)
execute_query(connection, table_updating.appointment_table_update)

procedures = read_query(connection, table_reading.display_procedures_table)
for procedure_data in procedures:
    print(procedure_data)
print()

patients = read_query(connection, table_reading.display_patients_table)
for patient_data in patients:
    print(patient_data)
print()

appointments = read_query(connection, table_reading.display_appointments_table)
for appointment_data in appointments:
    print(appointment_data)
print()