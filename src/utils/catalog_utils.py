from settings import collection , order_collection
import pymongo

def fetch_all_items():
    item_list = collection.find()
    return list(item_list)

def save_order(order_data):
    order_collection.insert_one(order_data)
   


# fetch_all_items()
