import mysql.connector
from models import ProductUpdate,ProductCreate

def get_db():
    connection = mysql.connector.connect(
    host = '127.0.0.1',
    port = '3306',
    user = 'root',
    database = 'store_db'
    )
    cursor = connection.cursor()
    return connection,cursor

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
    connection,cursor =mysql.connector.connect(host = '127.0.0.1',port = '3306',user = 'root')\
        ,connection.cursor()
    try:
        cursor.execute("create database store_db;")
        cursor.execute("use store_db;")
        cursor.execute(sql_query)
        connection.commit()
    except Exception as e:
        print(f"Error creating table: {e}")
    else:
        print("Table created successfully.")
    finally:
        cursor.close()
        connection.close()

def insert_user(user_values:ProductCreate):
    sql_quary = """
                insert into Products(name,description,price,quantity,category)
                values(%s,%s,%s,%s,%s);
                """
    connection,cursor = get_db()
    try:
        cursor.execute(sql_quary,(user_values.name,user_values.description,\
            user_values.price,user_values.quantity,user_values.category))
        connection.commit()
        return cursor.lastrowid
    except Exception as e:
        print(e)
    else:
        print("product added succesfully")
    finally:
        cursor.close()
        connection.close()

def get_all_products():
    sql_quary = "select * from Products;"
    connection,cursor = get_db()
    try:
        cursor.execute(sql_quary)
        connection.commit()
        return cursor.fetchall()
    except Exception as e:
        print(f'Error{e}')
    finally:
        cursor.close()
        connection.close()

def get_product_by_id(user_id:int):
    sql_quary = "select * from Products where id = %s;"
    connection, cursor = get_db()
    try:
        cursor.execute(sql_quary,(user_id,))
        return cursor.fetchall()
    except Exception as e:
        print(f'Error{e}')
    finally:
        cursor.close()
        connection.close()

def update_product(update_data:ProductUpdate):
    res = get_product_by_id(update_data["id"])
    id = update_data["id"]
    del update_data['id'] 
    if not res:
        return res
    sql_quary = "update Products set "
    for key in update_data.keys():
        sql_quary+= f"{key} = %s,"
    sql_quary = sql_quary[:len(sql_quary)-1]
    sql_quary+=f'where id = %s;'
    connection, cursor = get_db()
    try:
        cursor.execute(sql_quary,(tuple(update_data.values())+(id,)))
        connection.commit() 
    except Exception as e:
        print(f'Error{e}')
    else:
        print('product updated sucssecfuly')
        return True
    finally:
        cursor.close()
        connection.close()

def delete_product(product_id: int):
    res = get_product_by_id(product_id)
    if not res:
        return res
    sql_quary = "delete from Products where id = %s;"
    connection,cursor = get_db()
    try:
        cursor.execute(sql_quary,(product_id,))
        connection.commit()
    except Exception as e:
        print(f'Error{e}')
    else:
        print("product deleted sucssesfuley")
        return True
    finally:
        cursor.close()
        connection.close()
        
def get_product_by_category(category:str):
    connection,cursor = get_db()
    sql_quary = "select * from Products where category = %s;"
    try:
        cursor.execute(sql_quary,(category,))
        return cursor.fetchone()
    except Exception as e:
        print(f'Error{e}')
    else:
        print("sucsses")
    finally:
        cursor.close()
        connection.close()
        
def get_product_by_name(name:str):
    sql_quary = "select * from Products where name = %s;"
    connection,cursor = get_db()
    try:
        cursor.execute(sql_quary,(name,))
        return cursor.fetchone() 
    except Exception as e:
        print(f'Error{e}')
    else:
        print("sucsses")
    finally:
        cursor.close()
        connection.close()   
        
def out_of_stock():
    connection,cursor = get_db()
    sql_quary = "select * from Products where quantity = 0"
    try:
        cursor.execute(sql_quary)
        return cursor.fetchall()
    except Exception as e:
        print(f"Error:{e}")
    else:
        print("sucsses")
    finally:
        cursor.close()
        connection.close()
    
def get_expensive_products():
    sql_quary = "select * from Products where price>1000"
    connection,cursor = get_db()
    try:
        cursor.execute(sql_quary)
        return cursor.fetchall()
    except Exception as e:
        print(f'Error:{e}')
    else:
        print("success")
    finally:
        cursor.close()
        connection.close()
        
def get_sorted_by_price():
    sql_quary = "select * from Products order by price;"
    connection,cursor = get_db()
    try:
        cursor.execute(sql_quary)
        return cursor.fetchall()
    except Exception as e:
        print(f'Error:{e}')
    else:
        print('success')
    finally:
        cursor.close()
        connection.close()
        
def get_products_amount():
    sql_quary= "select sum(quantity) from Products;"
    connection,cursor = get_db()
    try:
        cursor.execute(sql_quary)
        return cursor.fetchone()
    except Exception as e:
        print(f"Error:{e}")
    else:
        print("success")
    finally:
        cursor.close()
        connection.close()
        
        
        
