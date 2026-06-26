import pymongo
from db_connect import get_database
from constants import (
    MESSAGE_CREATE_ERROR,
    MESSAGE_DELETE_ERROR,
    MESSAGE_EXIT_DB_FAILED,
    MESSAGE_PIPELINE_COMPLETE,
    MESSAGE_READ_ERROR,
    MESSAGE_START_PIPELINE,
    MESSAGE_TEST_CREATE,
    MESSAGE_TEST_DELETE,
    MESSAGE_TEST_READ,
    MESSAGE_TEST_READ_AGAIN,
    MESSAGE_TEST_READ_FINAL,
    MESSAGE_TEST_UPDATE,
    MESSAGE_UPDATE_ERROR,
    MESSAGE_USER_CREATED,
    MESSAGE_USER_FOUND,
    MESSAGE_USER_NOT_FOUND,
    MESSAGE_USER_REMOVED,
    MESSAGE_USER_UPDATE_NO_CHANGE,
    MESSAGE_USER_UPDATED,
    SAMPLE_USER_CITY,
    SAMPLE_USER_COUNTRY,
    SAMPLE_USER_NAME,
    SAMPLE_USER_NEW_ROLE,
    SAMPLE_USER_ROLE,
    USER_FIELD_ADDRESS,
    USER_FIELD_CITY,
    USER_FIELD_COUNTRY,
    USER_FIELD_NAME,
    USER_FIELD_ROLE,
    USERS_COLLECTION,
    USER_FIELD_EMAIL,
    SAMPLE_USER_EMAIL,
    MESSAGE_TEST_BOUNCER,
    MESSAGE_TEST_BOUNCER_USER1,
    MESSAGE_TEST_BOUNCER_USER2,
    SAMPLE_BOUNCER_USER1_NAME,
    SAMPLE_BOUNCER_USER2_NAME
)

db = get_database()

if db is None:
    print(MESSAGE_EXIT_DB_FAILED)
    exit()

user_collection = db[USERS_COLLECTION]


def create_unique_email_index():
    try:
        index_name = user_collection.create_index(
            [(USER_FIELD_EMAIL, pymongo.ASCENDING)], 
            unique=True
        )
        print(f"Unique Email Index Verified/Created: {index_name}")
    except Exception as e:
        print(f"Index error (Duplicate email blocked!): {e}")

def create_user(name, email, role, city, country):
    try:
        user_document = {
            USER_FIELD_NAME: name,
            USER_FIELD_EMAIL: email,  
            USER_FIELD_ROLE: role,
            USER_FIELD_ADDRESS: {
                USER_FIELD_CITY: city,
                USER_FIELD_COUNTRY: country
            }
        }
        result = user_collection.insert_one(user_document)
        print(MESSAGE_USER_CREATED.format(name=name, inserted_id=result.inserted_id))
    except Exception as e:
        print(MESSAGE_CREATE_ERROR.format(error=e))

def read_user(target_name):
    try:
        user = user_collection.find_one({USER_FIELD_NAME: target_name})
        if user:
            print(MESSAGE_USER_FOUND.format(user=user))
        else:
            print(MESSAGE_USER_NOT_FOUND.format(name=target_name))
    except Exception as e:
        print(MESSAGE_READ_ERROR.format(error=e))

def update_user_role(target_name, new_role):
    try:
        result = user_collection.update_one(
            {USER_FIELD_NAME: target_name},
            {"$set": {USER_FIELD_ROLE: new_role}}
        )
        if result.modified_count > 0:
            print(MESSAGE_USER_UPDATED.format(name=target_name, role=new_role))
        else:
            print(MESSAGE_USER_UPDATE_NO_CHANGE.format(role=new_role))
    except Exception as e:
        print(MESSAGE_UPDATE_ERROR.format(error=e))

def delete_user(target_name):
    try:
        result = user_collection.delete_one({USER_FIELD_NAME: target_name})
        if result.deleted_count > 0:
            print(MESSAGE_USER_REMOVED.format(name=target_name))
        else:
            print(MESSAGE_USER_NOT_FOUND.format(name=target_name))
    except Exception as e:
        print(MESSAGE_DELETE_ERROR.format(error=e))

if __name__ == "__main__":
    print(MESSAGE_START_PIPELINE)
    
    create_unique_email_index()
    
    name = SAMPLE_USER_NAME
    email = SAMPLE_USER_EMAIL  
    
    print(MESSAGE_TEST_CREATE)
    create_user(name, email, SAMPLE_USER_ROLE, SAMPLE_USER_CITY, SAMPLE_USER_COUNTRY)
    
    print(MESSAGE_TEST_READ)
    read_user(name)
    
    print(MESSAGE_TEST_UPDATE)
    update_user_role(name, SAMPLE_USER_NEW_ROLE)
    
    print(MESSAGE_TEST_READ_AGAIN)
    read_user(name)
    
    print(MESSAGE_TEST_DELETE)
    delete_user(name)
    
    print(MESSAGE_TEST_READ_FINAL)
    read_user(name)
    
    print(MESSAGE_TEST_BOUNCER)
    
    print(MESSAGE_TEST_BOUNCER_USER1)
    create_user(SAMPLE_BOUNCER_USER1_NAME, email, SAMPLE_USER_ROLE, SAMPLE_USER_CITY, SAMPLE_USER_COUNTRY)
    
    print(MESSAGE_TEST_BOUNCER_USER2)
    create_user(SAMPLE_BOUNCER_USER2_NAME, email, SAMPLE_USER_ROLE, SAMPLE_USER_CITY, SAMPLE_USER_COUNTRY)
    
    delete_user(SAMPLE_BOUNCER_USER1_NAME)
    
    print(MESSAGE_PIPELINE_COMPLETE)