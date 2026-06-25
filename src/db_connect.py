import os
from pymongo import MongoClient
from dotenv import load_dotenv

from constants import DATABASE_NAME, MESSAGE_DB_CONNECTION_FAILED, MESSAGE_DB_CONNECTION_SUCCESS, MONGO_URL_ENV

load_dotenv()

def get_database():
    try:
        url = os.getenv(MONGO_URL_ENV)
        client = MongoClient(url)
        db = client[DATABASE_NAME]
        print(MESSAGE_DB_CONNECTION_SUCCESS)
        return db
    except Exception as e:
        print(MESSAGE_DB_CONNECTION_FAILED.format(error=e))
        return None
