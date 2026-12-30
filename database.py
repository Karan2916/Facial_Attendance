from pymongo import MongoClient

from mongo_config import get_mongodb_uri

client = MongoClient(get_mongodb_uri())


def get_collection(database_name: str, collection_name: str):
    return client[database_name][collection_name]
