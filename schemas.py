from pydantic import BaseModel
from typing import List


class Item(BaseModel):
    id:int
    name:str
    brand:str
    description :str
    price :int

class Cart(BaseModel):
    id:int
    name:str
    status:str
    quantity:int
    total:float

class order(BaseModel):
    username:str
    email:str
    ph_no:str
    gender:str
    address:str

# items: List[Item] =[
#     Item(id=1, name="Casual Tee", brand="Nike", description="Comfortable cotton-fabric shoe for daily wear."),
#     Item(id=2, name="Sports Tee", brand="Adidas", description="Breathable fabric, perfect for workouts."),
#     Item(id=3, name="Sports Tee", brand="Puma", description="Breathable fabric, perfect for workouts."),
#     Item(id=4, name="Sports Tee", brand="Sparks", description="Breathable fabric, perfect for workouts."),
#     Item(id=5, name="Sports Tee", brand="Bata", description="Breathable fabric, perfect for workouts."),
#     Item(id=6, name="Sports Tee", brand="Reebok", description="Breathable fabric, perfect for workouts."),
#     Item(id=7, name="Sports Tee", brand="ASICS", description="Breathable fabric, perfect for workouts."),
#     Item(id=8, name="Sports Tee", brand="Woodland", description="Breathable fabric, perfect for workouts."),
#     Item(id=9, name="Sports Tee", brand="Skechers", description="Breathable fabric, perfect for workouts."),
#     Item(id=10, name="Sports Tee", brand="Crocs", description="Breathable fabric, perfect for workouts."),

# ]