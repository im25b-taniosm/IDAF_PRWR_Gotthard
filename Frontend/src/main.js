// import { WebSocketConnection }  from './Api/api.js';
// const body = document.querySelector('body');
// const p = document.createElement('p');
// WebSocketConnection.construct('http://127.0.0.1:8000/MongoDB').then((ws)=>{
// ws.fetch_db_data([{
//     'func_name':'find',
//     'collection_name':'PrWR_Geschichtsdaten',
//     'params':{'filter':{'custom_id':'1'}}
// },{
//     'func_name':'to_list',
//     'params':{}
// }]).then((result)=> {
//     p.textContent = `Content: ${WebSocketConnection.parse_json_response(result)}`
//     body.append(p)
// })}
// );