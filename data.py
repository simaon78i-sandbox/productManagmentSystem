from pydantic import BaseModel
import mysql.connector

connection = mysql.connector.connect(
    host = '127.0.0.1',
    port = '3306',
    user = 'root',
    password = 'simaon78I#',
    database = 'store_db'
    )

cursor = connection.cursor()

class Product(BaseModel):
    name: str
    description: str
    price:float
    quantity:int
    category:str
    

def create_table():
    sql_query = """
            create table if not exists Products(
                id int primary key auto_increment,
                name varchar(100) not null,
                description varchar(255) not null,
                price decimal(10,2),
                quantity int not null,
                category varchar(50) not null,
                created_at timestamp default current_timestamp);"""
    try:
        cursor.execute(sql_query)
        connection.commit()
    except Exception as e:
        print(f"Error creating table: {e}")
    else:
        print("Table created successfully.")

        
    finally:
        connection.close()

create_table()
        