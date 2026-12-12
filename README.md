## This is Products Managment System
### this system is giving you the option to add product,find product by id,get all the products,update an existing product and deleting a product.

### this project was builed with FastApi library and Uvicorn in python using Pydentic for validation.
### DataBase: MYSQL inside docker dontainer.

### To use the project follow the steps:

```
git clone https://github.com/simaon78ifrac-del/productManagmentSystem.git

cd productManagmentSystem

py -m venv .venv

.venv/Scripts/Activate.ps1

pip install -r requirements.txt

docker desktop start

docker start sql_container

uvicorn server:app --reload --reload-exclude ".venv"

```

### and to use UI for the project i used UI swagger in this url:

```
http://127.0.0.1:8000/docs
```

### Author: Shimon Ifrach. All rights reserved by MIT Licence
