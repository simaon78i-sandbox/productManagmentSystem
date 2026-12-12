from fastapi import FastAPI,status,HTTPException
import data
from models import ProductCreate,ProductUpdate

app = FastAPI()

@app.get('/products',status_code=status.HTTP_200_OK)
def get_all_products():
    products = data.get_all_products() if products else []
    return products

@app.get('/products/{id}')
def get_product_by_id(product_id:int):
    res = data.get_product_by_id(product_id)
    if not res:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Product not exists!")
    return res

@app.post('/products/{id}',status_code=status.HTTP_200_OK)
def insert_product(product:ProductCreate):
    data.insert_user(product)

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
    
