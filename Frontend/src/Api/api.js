/**
 * @typedef {string | number | boolean | null | JSONABLE[] | Object<string, JSONABLE>} JSONABLE
 * 
 */
export class WebSocketConnection {
    /**
     * Creates a class instance of WebSocketConnection. Do not use this function manually instead initialize the class using the construct method. 
     * If you use this function and the connection is not established yet errors will occur.
     * @param {WebSocket} websocket_connection The Websocket connection that should be used.
     */
    constructor (websocket_connection) {
        this.websocket = websocket_connection;
    }
    /**
     * Creates an instance of WebSocketConnnection and waits until the connection is open before instansiation.
     * @param {String} url The url for the Websocket connection.
     * @returns {WebSocketConnection} The created instance. 
     */
    static async construct (url) {
        const ws = new WebSocket(url);
        await new Promise((resolve,reject) => {
            ws.addEventListener('open',function on_open(){
                ws.removeEventListener('open',on_open);
                resolve(null);  
            })
        })
        return new WebSocketConnection(ws);
    };
     /**The data to send to the Websocket.
      Send the given message to the Websocket and waits asynchronously for the response.
    * @param {JSONABLE} data The data to send to the Websocket.
    * @returns {JSONABLE} The response from the Websocket.
     */
    async fetch_db_data(data) {
        const ws = this.websocket
        const promise = new Promise((resolve)=> {
            this.websocket.addEventListener('message',function handler (event) {
                ws.removeEventListener('message',handler);
                resolve(JSON.parse(event.data));
            })
        })
        this.websocket.send(JSON.stringify(data));
        return await promise
        
    };  
    /**
     * Parses the given response of the websocket in form of a String.
     * @param {Object} result The response of the Websocket.
     * @returns {String} The parsed result.
     */
    static parse_json_response(result) {
        const response = result['result']
        if (response !== undefined) {
            return response
        };
        return result['error'];
    };
};