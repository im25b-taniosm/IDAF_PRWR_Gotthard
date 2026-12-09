from __future__ import annotations
import inspect
from types import EllipsisType
import types
from fastapi import WebSocket
from fastapi.websockets import WebSocketState
import typing

if typing.TYPE_CHECKING:
    from db.db_manager import Db_Manager

class DataStructure(typing.TypedDict):
    func_name:str
    # custom_id:str
    params:dict[str,typing.Any]
    #the rest depends on the function and is optional

class DataWithCollectionStructure(typing.TypedDict):
    func_name:str
    # custom_id:str
    collection_name:str
    params:dict[str,typing.Any]

class CustomWebsocket:
    def __init__(self,websocket:WebSocket) -> None:
        self.websocket = websocket

    async def __aenter__(self):
        await self.websocket.accept()

    async def __aexit__(self, exc_type, exc, tb):
        if not self.websocket.client_state == WebSocketState.DISCONNECTED:
            await self.websocket.close()

    async def handle_json(self,data:DataStructure,func_source:object,only_allowed_functions:list[str]=[]):
        if not validate_typed_dict(data,DataStructure):
            return {'error':'Invalid dictionary structure given.'}
        func_name = data['func_name']
        data.pop('func_name')
        call_params = {**data['params']}
        func = getattr(func_source,func_name,None)
        if not callable(func) or func_name not in only_allowed_functions:
            return {'error':'Invalid function name given.'}
        try:
            # print(call_params)
            result = func(*call_params.values())
            if inspect.isawaitable(result):
                result = await result
            return {'result':result}
        except TypeError:
            return {'error':f'Either the type, the order or the amount of parameters doesn\'t match the ones the function takes. Recived: {list(call_params.values())} '
            f'Expected: {list(inspect.signature(func).parameters.values())}'} 

    def handle_multiple_json(self,datas:list[DataStructure],func_source:object,only_allowed_functions:list[str]=[]):
        result = self.handle_json(datas[0],func_source,only_allowed_functions)
        for data in datas[0:]:
            result = self.handle_json(data,result,only_allowed_functions)
        return {'result':result}


    async def handle_json_with_collection(self,data:DataWithCollectionStructure,func_source:Db_Manager,only_allowed_functions:list[str]=[]):
        if 'collection_name' not in data.keys():
            return {'error':'Invalid dictionary structure given.'}
        collection = func_source.get_collection(data['collection_name'])
        data.pop('collection_name')
        return await self.handle_json(data,collection,only_allowed_functions)

    async def handle_multiple_json_with_collection(self,datas:list[DataWithCollectionStructure],func_source:Db_Manager,only_allowed_functions:list[str]=[]):
        if 'collection_name' not in datas[0].keys():
            return {'error':'Invalid dictionary structure given.'}
        collection = func_source.get_collection(datas[0]['collection_name'])
        result = collection
        for data in datas:
            if 'collection_name' in data.keys():
                data.pop('collection_name') 
            if data['params']:
                print(data)
                # print(list(collection.find({})))
                # print(collection.count_documents(*list(data['params'].values())[0]))
                print(collection.find(*data['params'].values()).to_list())         # pyright: ignore[reportArgumentType]
            data = await self.handle_json(data=data,func_source=result,only_allowed_functions=only_allowed_functions)
            result = data.get('result')
            if result is None:
                return {'result':data['error']}
        return {'result':result}
            

def validate_typed_dict(data,typed_dict:Type[TypedDict]):#Type[x] means a subclass of x.#type:ignore
    correct = False
    hints = typing.get_type_hints(typed_dict)
    if not isinstance(data,dict):
        return correct
    if len(list(data.keys())) < len(list(hints.keys())):
        return correct
    return all(check_with_complex_types(data.get(expected_key),expected_value) for expected_key,expected_value in hints.items())

def check_with_complex_types(obj:typing.Any,expected_type:type[typing.Any]) -> bool:
    if expected_type is typing.Any:
            return True
    parent_type = typing.get_origin(expected_type)
    if parent_type is None:
        return isinstance(obj,expected_type)
    child_types = typing.get_args(expected_type)

    if parent_type in (typing.Union,types.UnionType):
        return any(check_with_complex_types(obj,type) for type in typing.get_args(expected_type))
    elif parent_type is typing.Literal:
        return obj in child_types
    
    
    if not child_types:
        return isinstance(obj,parent_type)
    if not isinstance(obj,parent_type):
        return False
    # match type(obj):
    if isinstance(obj,dict):
        if len(child_types) != 2:
            return False
        return all(check_with_complex_types(k,child_types[0]) and check_with_complex_types(v,child_types[1]) for k,v in obj.items()) 
     
    elif isinstance(obj,list):
        if len(child_types) != 1:
            return False
        return all(check_with_complex_types(item,child_types[0]) for item in obj)
    
    elif isinstance(obj,tuple): 
        if EllipsisType not in child_types:
            if len(obj) != len(child_types):
                return False
            else:
                return all(check_with_complex_types(obj[index],child_type) for index, child_type in enumerate(child_types))
        else:
            return all(check_with_complex_types(item,child_types[0]) for item in obj)
    elif isinstance(obj,set) or isinstance(obj,frozenset):
        if len(child_types) != 1:
            return False
        return all(check_with_complex_types(item,child_types[0]) for item in obj)
    
    else:
        return isinstance(obj,parent_type)