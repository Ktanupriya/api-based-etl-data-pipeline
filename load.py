import json
import sqlite3
import os

def load_data():
    with open("data/processed/clean_users.json", "r") as file:
        users=json.load(file)

    os.makedirs("database", exist_ok=True) #exist_ok=True means: if the folder already exists, don't show an error.

    connection=sqlite3.connect(
        "database/users.db" #If users.db doesn't exist, SQLite automatically creates it.
    )

    #A cursor is an object that allows Python to execute SQL commands inside the database./sends SQL commands to the database.
    cursor=connection.cursor()

    cursor.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY,
                    name TEXT,
                    email TEXT,
                    city TEXT,
                    company TEXT
                    )
                """)

    for user in users:
        cursor.execute("""
            INSERT OR REPLACE INTO users
            (id, name, email, city, company)
            VALUES (?, ?, ?, ?, ?)
        """, ( 
            #Supplying the actual values. This provides the values for those five placeholders.
            user["id"],
            user["name"],
            user["email"],
            user["city"],
            user["company"]
        ))
        
    connection.commit() #saves the database changes permanently.

    print("Data loaded successfully!")

    cursor.execute("SELECT * FROM users")

    rows = cursor.fetchall() #fetchall: retrieves all rows returned by the SELECT query.

    print("Total records:", len(rows))

    # for row in rows:
    #     print(row)

    connection.close()
    
# load_data()
