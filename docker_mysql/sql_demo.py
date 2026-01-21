import pymysql

def create_connection():
    return pymysql.connect(
        host="mysql_db",
        user="root",
        password="root",
        database='userinfo'
    )

def create_table(connection):
    cursor = connection.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS names (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(255),
            address VARCHAR(255)
        )               
    """)
    connection.commit()
    cursor.close()

def insert_data(connection, name, address):
    cursor = connection.cursor()
    cursor.execute(
        "INSERT INTO names (name, address) VALUES (%s, %s)",
        (name, address)
    )
    connection.commit()
    cursor.close()
    with open("servers.txt", "a") as file:
        file.write(name+" "+address+"\n")
    
def fetch_all_data(connection):
    cursor = connection.cursor()
    cursor.execute("SELECT name, address FROM names")
    
    data = [
        {
            "name": row[0],
            "address": row[1]
        }
        for row in cursor.fetchall()
    ]
    
    cursor.close()
    return data

def main():
    connection = create_connection()
    create_table(connection)
    
    while True:
        print("1. Add a name")
        print("2. Show all data")
        print("3. Quit")
        choice = input("Enter your choice: ")
        
        if choice == "1":
            name = input("Enter a name: ")
            address = input("Enter address: ")
            insert_data(connection, name, address)
            print(f"Name: '{name}' and Address: '{address}' added to the database.")
        elif choice == "2":
            data = fetch_all_data(connection)
            if data:
                print("Data in the database:")
                for i in data:
                    print(i)
            else:
                print("No data found in the database.")
        elif choice == "3":
            print("Goodbye")
            break
        else:
            print("Invalid choice. Please try again.")
    
    connection.close()

if __name__ == "__main__":
    main()
