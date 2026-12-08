import { WebSocketConnection } from "../Api/api";

/** Erstellt ein Element mit den Historischen daten. Die Daten werden vom Backend abgerufen und mit den angegebenen Parameter identifiziert. 
 * @param {WebSocketConnection} ws Die Websocket Verbindung.
 * @param {String} tab Der Name des Tabs.
 * @param {String} section Der Name des Abschnitts.
 * @param {String} id Der Identifizierer der Daten. Bspw. "Baubeginn". 
 */
export default async function HistorischeDaten(ws,tab,section,id) {
    const data = WebSocketConnection.parse_json_response(
        await ws.fetch_db_data({
            'custom_id':`${tab}#${section}#${id}`,
            'func_name':'find',
            'collection_name':'PrWR_Geschichtsdaten'
        })
    )
    return (
        data
    )
}