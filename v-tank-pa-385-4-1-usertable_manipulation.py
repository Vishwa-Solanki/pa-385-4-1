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

# 2. Creating Method:
# Create a file named usertable_manipulation.py. Create a Python program with the following methods: 
            # generate_user_table()
            # get_all_users()
            # get_user_by_name(name)
            # validate_user(email, password)
            # update_user(email, name, password)


import mysql.connector as mydbconnection
from mysql.connector import Error

# # generate_user_table()
# # get_all_users()
# # get_user_by_name(name)
# # validate_user(email, password)
# # update_user(email, name, password)


# 3. generate_user_table() Method:
# ➢ Establish a connection to the RegistrationDB.
# ➢ Create a user table with the following fields/columns
# ➢ Insert the following values into the table:

def generate_user_table():
    try:
        conn = mydbconnection.connect(database= 'RegistrationDB', user='root', password = 'root')
        cursor = conn.cursor()
        create_user_table_query = "CREATE TABLE `user` (`email` varchar(100) NOT NULL,\
                                    `Name` varchar(50) NOT NULL,\
                                    `Password` varchar(30) NOT NULL)"
        cursor.execute(create_user_table_query)
        print("Table is created")

        mySql_insert_query = """INSERT INTO user (email, Name, Password) 
                           VALUES (%s, %s, %s) """

        records_to_insert = [('ywbaek@perscholas.org', 'young', 'letsgomets'),
                         ( 'mcordon@perscholas.org', 'marcial', 'perscholas'),
                         ( 'mhaseeb@perscholas.org', 'haseeb', 'platform')]
        
        cursor.executemany(mySql_insert_query,records_to_insert)
        conn.commit()
        print(cursor.rowcount, "Records inserted successfully into Laptop table")

    except Error as e:
        print(f"Failed to create Table: {e}")
    
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()
            print("Db Connection is Closed")
            
generate_user_table()


# 4. get_all_users() Method:
# ➢ Establish a connection to the RegistrationDB.
# ➢ Print out the email, name, and password of all users.

def get_all_users():
    try:
        conn = mydbconnection.connect(database = 'RegistrationDB', user='root', password = 'root')
        cursor = conn.cursor()
        select_query = "Select * \
                                from user"
        cursor.execute(select_query)
        all_users = cursor.fetchall()
        print("---------------All users list:----------------")
        if all_users:
            for row in all_users:
                print(f"Email: {row[0]}, Name: {row[1]}, Password: {row[2]}")
        else:
            print("Database Empty")

    except Error as e:
        print(f"Failed to get all users: {e}")
    
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()
            print("Db Connection is Closed")

# get_all_users()

# 5. get_user_by_name(name) Method:
# ➢ Establish a connection to the RegistrationDB.
# ➢ Print out the email and password of the user with the given name.

def get_user_by_name(name):
    try:
        conn = mydbconnection.connect(database = 'RegistrationDB', user='root', password = 'root')
        cursor = conn.cursor()
        select_query = "Select * \
                                from user\
                                where name = %s"
        record = (name,)
        cursor.execute(select_query,record)
        matching_user = cursor.fetchall() # fetchone() grabs the single matching row, or returns None if no match is found. and .fetchall fetches all matching rows
        print("---------------All users list:----------------")
        if matching_user:
            for row in matching_user:
                print(f"Email: {row[0]}, Name: {row[1]}, Password: {row[2]}")
        else:
            print("User doesnot Exists")

    except Error as e:
        print(f"Failed to get user: {e}")
    
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()
            print("Db Connection is Closed")

# get_user_by_name(name) 

# 6. validate_user(email, password) Method:
# ➢ Establish a connection to the RegistrationDB.
# ➢ Return True if a user exists with the given email and password. Return False otherwise.

def  validate_user(email, password):
    try:
        conn = mydbconnection.connect(database = 'RegistrationDB', user='root', password = 'root')
        cursor = conn.cursor()
        select_query = "Select * \
                                from user\
                                where email = %s and Password = %s"
        record = (email,password)
        cursor.execute(select_query,record)
        matching_user = cursor.fetchall() 
        if matching_user:
            return True
        else:
            return False

    except Error as e:
        print(f"Failed to validate info: {e}")
        return False
    
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()
            print("Db Connection is Closed")

# 7. update_user(email, name, password) method:
# ➢ Establish a connection to the RegistrationDB.
# ➢ For the user with the given email, set the values of name and password to the given name and password.
# ➢ Return True if successful, False otherwise.
# ➢ Test the functions by running them in the program.
# ➢ Check the database manually to see if the changes are applied correctly.

def update_user(email, name, password):
    try:
        conn = mydbconnection.connect(database = 'RegistrationDB', user='root', password = 'root')
        cursor = conn.cursor()
        update_query = "Update user \
                        set name= %s,\
                            password = %s\
                        where email = %s"
        record = (name, password, email)
        cursor.execute(update_query,record)
        conn.commit()
        print(cursor.rowcount, "Records Updated")

        if cursor.rowcount > 0:
            return True
        else:
            return False

    except Error as e:
        print(f"Failed to update database: {e}")
        return False
    
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()
            print("Db Connection is Closed")

# update_user(email, name, password) 

def user_input():
    while True:
        try:
            print("\nDatabase management System")
            print("1. View All Users")
            print("2. Get User by name")
            print("3. Vaidate User by Email and Password")
            print("4. Update User")
            print("5. Quit")
            user_choice = int(input("Please Enter One of These 'Numbers': "))

            if user_choice == 1:
                get_all_users()
            elif user_choice == 2:
                name = input("Enter User Name: ")
                get_user_by_name(name)
            elif user_choice == 3:
                email = input("Enter User Email: ")
                password = input("Enter User Password: ")
                success = validate_user(email, password)
                if success:
                    print("Validation Suceesfull!")
                else:
                     print("Validation Failed!")
            elif user_choice == 4:
                email = input("Enter User Email: ")
                name = input("Enter User Name: ")
                password = input("Enter User Password: ")
                updated = update_user(email, name, password)
                if updated:
                    print("Records Updated")
                else:
                    print(f"No user found with {email}")
            elif user_choice == 5:
                print("You Chose not to Participate, Goodbye!!")
                break
            else:
                print("Invalid Choice, Please Enter Numbers Between 1-3")
                

        except ValueError as v:
            print("invalid literal for Numbers. Do not make an attempt to enter anything other than Numbers")
        
user_input()