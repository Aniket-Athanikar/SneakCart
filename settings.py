
from pymongo import MongoClient


###### Database Settings ######
client = MongoClient("mongodb+srv://athanikaraniket494:India123@cluster0.keemokp.mongodb.net")

db = client.FastCart 
collection = db.Items
order_collection=db.order


# def fetch_all_items():
#     item_list = list(collection.find())
#     print(item_list)


# fetch_all_items()