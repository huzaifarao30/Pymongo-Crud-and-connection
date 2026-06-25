import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

def create_and_insert():
    try:
        url = os.getenv("MONGO_URL")
        client = MongoClient(url)

        my_new_db = client['ecom_db']
        user_collection = my_new_db['users']

        user_document = {
            "name" : "Huzaifa Rao",
            "role" : "SuperVisor",
            "address" : {
                "city" : "Islamabad",
                "country" : "Pakistan"
            }
        }

        result = user_collection.insert_one(user_document)
        print(f"Success! Document inserted with ID: {result.inserted_id}")
        
    except Exception as e:
        print(f"Database error occurred: {e}")

if __name__ == "__main__":
    create_and_insert()