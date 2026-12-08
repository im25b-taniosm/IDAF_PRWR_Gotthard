
import typing
import pymongo
# from collections.structures import coll_structure
from .collections.collection import CustomCollection

collection_structure = typing.TypeVar('collection_structure')

class Db_Manager:
    def __init__(self,db_name:str,port:str='27017',host:str='localhost') -> None:
        self.db_name = db_name
        self.port = port
        self.host = host
        self.conn_link = f'mongodb://{host}:{port}/'
        self.connection = pymongo.MongoClient(self.conn_link)
        self.db = self.connection[db_name]

    def get_collection(self,collection_name:str):
        collection = self.db[collection_name]
        return CustomCollection(database=collection.database,name=collection.name,codec_options=collection.codec_options,read_preference=collection.read_preference,
                                write_concern=collection.write_concern,read_concern=collection.read_concern)#create is not needed here because it would have been created by now
                                #and session is only needed for create
