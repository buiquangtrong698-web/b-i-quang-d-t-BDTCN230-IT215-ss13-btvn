from pydantic import BaseModel

class menuitemcreate(BaseModel):
    id:int
    dish_name:str
    dish_code:str
    calorie_count:int
    price:float
    status:str

  









