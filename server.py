from fastapi import FastAPI,status
import data
from models import Product

app = FastAPI()

@app.get('/products',status_code=status.HTTP_200_OK)
def get_all_products():
    products = data.get_all_products()
    print(products)

@app.post('/products/{id}')
def insert_product(product:Product):
    ...


    
