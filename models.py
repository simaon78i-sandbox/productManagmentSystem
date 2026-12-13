from pydantic import BaseModel, Field


class ProductCreate(BaseModel):
    name: str = Field(min_length=2,pattern=r'\S{2}')
    description: str = Field(min_length=1,pattern=r'\S{1}')
    price:float = Field(gt=0)
    quantity:int = Field(gt=-1)
    category:str = Field(min_length=1,pattern=r'\S{1}')

class ProductUpdate(BaseModel):
    id: int = Field(gt = 0)
    name: str|None = Field(default=None,min_length=2,pattern=r'\S{2}')
    description: str|None = Field(default=None,min_length=1,pattern=r'\S{1}')
    price:float|None = Field(default=None,gt=0)
    quantity:int|None = Field(default=None,gt=-1)
    category:str|None = Field(default=None,min_length=1,pattern=r'\S{1}')
    
    
  