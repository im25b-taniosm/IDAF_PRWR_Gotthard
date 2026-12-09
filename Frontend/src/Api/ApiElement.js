import { WebSocketConnection } from "./api.js";

/** Erstellt ein Element mit den Historischen daten. Die Daten werden vom Backend abgerufen und mit den angegebenen Parameter identifiziert. 
 * @param {WebSocketConnection} ws Die Websocket Verbindung.
 * @param {String} tab Der Name des Tabs.
 * @param {String} section Der Name des Abschnitts.
 * @param {String[]} ids Der Identifizierer der Daten. Bspw. "Baubeginn".
 * @param {Object<string, import("./api.js").JSONABLE >[]} additional_funcs Namen und Parameter von zusätzliche Funktionen die auf das Resultat der vorherigen Funktion ausgeführt werden.
 */
export async function HistorischeDatenHolen(ws,tab,section,ids,additional_funcs) {
    let real_id = null
    let counter = 0
    for (const id of [...ids].reverse()){
        counter+=1
        if (real_id === null) {
            real_id=id
        }  
        if (counter === ids.length){
            real_id = {'fields':{'$elemMatch':{'id':real_id}}}
            continue
        }
        real_id = {'text':{'$elemMatch':real_id}}
    }
    let query = {
            // `${tab}#${section}#${id}`,
            'func_name':'find',
            'collection_name':'PrWR_Geschichtsdaten',
            'params':{'filter':{'tab':tab,'sections':{'$elemMatch':{
                'section':section,
                ...real_id //this is to actually use the value and else it is considered as a name               
            }}}}
        }
    if ( additional_funcs.length > 0 ) {
        query = [query,...additional_funcs]
    }
    const data = WebSocketConnection.parse_json_response(
        await ws.fetch_db_data(query))
    return data
};