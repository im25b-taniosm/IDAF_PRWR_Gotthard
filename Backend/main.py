import sys
sys.path.insert(0,r'C:\BZZ\PrWR\IDAF_PRWR_Gotthard\Backend')
import typing
import pymongo
from fastapi import FastAPI, WebSocket,WebSocketDisconnect
from db.db_manager import Db_Manager
from websocket.websocket import CustomWebsocket,DataWithCollectionStructure
from pymongo.cursor import Cursor
import uvicorn
conn = pymongo.MongoClient('mongodb://localhost:27017/')
app = FastAPI()
db_manager = Db_Manager('PrWR_Geschichtsdaten',port='27017',host='localhost')


@app.websocket('/MongoDB')
async def connection(websocket_obj:WebSocket):
    ws = CustomWebsocket(websocket_obj)
    del websocket_obj
    async with ws:
        websocket_obj = ws.websocket
        while True:
            try:
                json_data = await websocket_obj.receive_json()
            except WebSocketDisconnect:
                break
            if isinstance(json_data,dict):
                json_data = typing.cast(DataWithCollectionStructure,json_data)
                result = ws.handle_json_with_collection(data=json_data,func_source=db_manager,only_allowed_functions=[
                'find','findOne','distinct','count_documents','estimated_document_count','aggregate','list_indexes','index_information','options','watch','find_raw_batches','to_list'])
            elif isinstance(json_data,list):
                json_data = typing.cast(list[DataWithCollectionStructure],json_data)
                result = await ws.handle_multiple_json_with_collection(datas=json_data,func_source=db_manager,only_allowed_functions=[
                'find','findOne','distinct','count_documents','estimated_document_count','aggregate','list_indexes','index_information','options','watch','find_raw_batches','to_list'])
            else:
                result = {'error':'The type of the json data provided is invalid please either provide a dict or string.'}
            try:
                await websocket_obj.send_json(result)
            except TypeError:
                await websocket_obj.send_json({'error':'The result of the called function could not be parsed to JSON.'})
            
if __name__ == '__main__':
    uvicorn.run(app)