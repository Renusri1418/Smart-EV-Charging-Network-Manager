
from pymongo import MongoClient
from util.property_util import PropertyUtil


class MongoConnection:

    @staticmethod
    def get_database():
        properties = PropertyUtil.get_property_string(
            "mongo.properties"
        )

        client = MongoClient(properties["mongo_uri"])
        return client[properties["mongo_database"]]
