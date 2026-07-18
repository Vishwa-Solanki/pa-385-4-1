# Creating a database named "RegistrationDB" using Python.
# Developing Python methods to interact with the database:
        # Creating a "user" table.
        # Inserting initial user data.
        # Retrieving all users' data.
        # Retrieving data for a specific user by name.
        # Validating user credentials.
        # Updating user information.
# Testing the implemented methods within the program.
# Verifying database changes manually.

# 1. Creating Database: 

import mysql.connector as mydbconnection
from mysql.connector import Error

def create_registration_database():
    try:
        conn = mydbconnection.connect(host= 'localhost', user='root', password = 'root')
        cursor = conn.cursor()
        create_database_query = "Create database if not Exists RegistrationDB"
        cursor.execute(create_database_query)
        print("Database Created")
    except Error as e:
        print(f"Failed to create database: {e}")
    
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()
            print("Db Connection is Closed")

create_registration_database()


