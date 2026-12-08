import typing
from bson import CodecOptions
from bson.raw_bson import RawBSONDocument
import pymongo
from pymongo.read_concern import ReadConcern
from pymongo.read_preferences import _ServerMode
from pymongo.results import InsertManyResult, InsertOneResult
from pymongo.synchronous.client_session import ClientSession
from pymongo.synchronous.collection import Collection
from pymongo.synchronous.cursor import Cursor
from pymongo.synchronous.database import Database

class CustomCollection[collection_structure](Collection):
    # def __init__(self,data:collection_structure) -> None:
    #     self.data = data
    def __init__(self, database: Database, name: str, create: bool | None = False, codec_options: CodecOptions | None = None, read_preference: _ServerMode | None = None, write_concern: pymongo.WriteConcern | None = None, read_concern: ReadConcern | None = None, session: ClientSession | None = None, **kwargs: typing.Any) -> None:
        super().__init__(database, name, create, codec_options, read_preference, write_concern, read_concern, session, **kwargs)

    def insert_one(self, document: collection_structure | RawBSONDocument, bypass_document_validation: bool | None = None, session: ClientSession | None = None, 
                   comment: typing.Any | None = None) -> InsertOneResult:
        
        return super().insert_one(document, bypass_document_validation, session, comment)

    def insert_many(self, documents: typing.Iterable[collection_structure | RawBSONDocument], ordered: bool = True, bypass_document_validation: bool | None = None, session: ClientSession | None = None, comment: typing.Any | None = None) -> InsertManyResult:
        return super().insert_many(documents, ordered, bypass_document_validation, session, comment)

    def find(self, *args: dict[typing.Any,typing.Any], **kwargs: dict[typing.Any,typing.Any]) -> Cursor:
        return super().find(*args, **kwargs)
    