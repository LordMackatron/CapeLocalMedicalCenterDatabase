# Python/MySQL Project (Capstone Project 01): Cape Local Medical Center Database

import mysql.connector
from mysql.connector import Error

import create_database_query
import tables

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


connection = create_server_connection("localhost", "root", "student", "Cape_Local_Medical_Center")


execute_query(connection, tables.create_physician_table)
execute_query(connection, tables.create_department_table)
execute_query(connection, tables.create_patient_table)
execute_query(connection, tables.create_nurse_table)
execute_query(connection, tables.create_appointment_table)
execute_query(connection, tables.create_procedure_table)