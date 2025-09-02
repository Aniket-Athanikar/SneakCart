from fastapi import FastAPI, Request, Form
from schemas import Item
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from src.utils.catalog_utils import fetch_all_items , order_collection
import json

app = FastAPI()

app.mount('/static', StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

@app.get('/home')
async def home(request: Request):
    item_list = fetch_all_items()
    print(item_list)
    return templates.TemplateResponse("home.html",{'request' :request ,'item_list' : item_list})

@app.get("/items/{item_id}")
async def get_item(request: Request, item_id: int):
    item_list = fetch_all_items()
    for item in item_list:
        if item["id"] == item_id:
            return templates.TemplateResponse("detail.html",{"request": request, "item": item})
    
    return {"error": "Item not found"}

cart = [] #tempeory list for holding cart list items

@app.post('/add_to_cart/{item_id}')
async def add_to_cart(request: Request, item_id: int, size: str = Form(...), qty: int = Form(...)):
    items = fetch_all_items()
    item = None
    for i in items:
        if i["id"] == item_id:
            item = i
            break

    if item:
        found = False
        for c in cart:
            if c["id"] == item_id and c["size"] == size:
                c["quantity"] += qty 
                found = True
                break

        if not found:
            cart.append({
                "id": item["id"],
                "name": item["name"],
                "brand": item["brand"],
                "price": item["price"],
                "image_url": item["image_url"],
                "size": size,
                "quantity": qty
            })
        message = f"{item['name']} has been added to cart."
    else:
        message = "Item Not Found"

    total = 0
    for c in cart:
        total += c["price"] * c["quantity"]

    return templates.TemplateResponse("cart.html",{'request':request,'message':'your shoe is added to cart', "cart":cart ,"total":total})

@app.get('/cart')
async def get_shoes(request: Request):
    total = 0
    for item in cart:
        total = total + item["price"]* item["quantity"]
    return templates.TemplateResponse("cart.html",{'request':request,"cart":cart, "total":total})

@app.post("/order")
async def order_page(request: Request):
    return templates.TemplateResponse("order.html",{"request":request})

# @app.get("/my_orders/{order_id}")
# async def my_orders(request: Request, order_id: int):
#     order_list = list(order_collection.find({"order_id": order_id}))
#     print(order_list,"##############")

#     if order_list:
#         return templates.TemplateResponse("my_orders.html", {"request": request, "order": order_list})
#     else:
#         return{"message":"Not placed any order yet...."}

@app.get("/my_orders")
async def my_orders_page(request: Request):
    return templates.TemplateResponse("my_orders.html", {"request": request, "order": None})

@app.post("/my_orders")
async def my_orders_lookup(request: Request, order_id: int = Form()):
    order = order_collection.find_one({"order_id": order_id})

    return templates.TemplateResponse("my_orders.html",{"request": request, "order": order, "order_id": order_id})
 
@app.post("/order_confirmed")
async def order_confirmed(request: Request,order_id: int= Form(),first_name: str = Form(),last_name: str = Form(), address: str = Form(),
                        phone: str = Form(),State: str = Form(),country: str = Form() ,email:str = Form(), pincode: str = Form()):
    
    username = f"{first_name} {last_name}"

    order_items = [] 
    for item in cart:  
        order_item = {
            "id": item["id"],
            "name": item["name"],
            "price": item["price"],
            "size": item["size"],
            "quantity": item["quantity"]
        }
        order_items.append(order_item)
    
    total =0
    for item in cart:
        item_total =item["price"]* item["quantity"] 
        total =total + item_total
    
    order_data = {
        "order_id":order_id,
        "username": username,
        "address": address,
        "phone": phone,
        "email": email,
        "state": State,
        "country": country,
        "pincode": pincode,
        "price": {"order_items": order_items, "total": total}
    }

    order_collection.insert_one(order_data)   
    # print("Order Data:", order_data)
    cart.clear()

    return templates.TemplateResponse("confirm.html",{"request":request})


# price":{"order_items":[[item1_id,item1_price],[item2_id,item2_price]],
# "total":sum(item_price)}   
