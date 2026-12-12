import models
from textwrap import dedent

def display_products(products:list[models.Product]):
    prod_num = 1
    display =""
    for product in products:
        display += dedent(f"""\n\n==================================
                                Product number {prod_num}
                            ==================================
                            name: {product.name}
                            description: {product.description}
                            price:{product.price}
                            quantity:{product.quantity}
                            category:{product.category}
                            
                            """)
        prod_num+=1
    return display



    