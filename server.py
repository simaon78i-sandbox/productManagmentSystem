from fastapi import FastAPI,status,HTTPException,Path,Query
import data
from models import ProductCreate,ProductUpdate


app = FastAPI(title="Product Management System")

@app.get('/products',status_code=status.HTTP_200_OK)
def get_all_products():
    products = data.get_all_products() if products else []
    return products

@app.get('/products/search')
def find_product_by_name(name:str = Query(min_length=1)):
    print(name)
    res = data.get_product_by_name(name)
    if not res:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="product not exists.")
    return res

@app.get('/products/out-of-stock',status_code=status.HTTP_200_OK)
def get_out_of_stock_products():
    return data.out_of_stock()

@app.get('/products/expensive')
def get_expensive_products():
    return data.get_expensive_products()

@app.get('/products/sorted')
def return_sorted_by_price():
    return data.get_sorted_by_price()

@app.get('/products/count')
def get_products_amount():
    return data.get_products_amount()

@app.get('/products/category/{category}')
def find_product_by_category(category:str = Path(min_length=1)):
    res = data.get_product_by_category(category)
    if not res:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Product not exists.")
    return res

@app.get('/products/{id}')
def get_product_by_id(product_id:int = Path(gt=0)):
    res = data.get_product_by_id(product_id)
    if not res:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Product not exists!")
    return res

@app.post('/products/{id}',status_code=status.HTTP_200_OK)
def insert_product(product:ProductCreate):
    return f"success {data.insert_user(product)}"
    

@app.put('/products/{id}',status_code=status.HTTP_200_OK)
def update_product_detailes(product:ProductUpdate):
    update_data = product.model_dump(exclude_unset=True)
    res = data.update_product(update_data)
    if not res:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Product not exists!")

@app.delete('/products/{id}',status_code=status.HTTP_200_OK)
def delete_product(product_id:int):
    res = data.delete_product(product_id)
    if not res:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Product not exists!")
    
if __name__=="__main__":
    data.create_table()