import { HistorischeDatenHolen } from "./Api/ApiElement";
import { WebSocketConnection } from "./Api/api";
async function set_up(){
    const ws = await WebSocketConnection.construct('http://127.0.0.1:8000/MongoDB')
    document.getElementsByTagName('HistorischeDaten').array.forEach(async element => {
        const tab = element.getAttribute("tab");
        const section = element.getAttribute("section");
        const ids = element.getAttribute("ids");
        const data = await HistorischeDatenHolen(ws,tab,section,ids);
        element.replaceWith(document.createTextNode(data));
    });
}
set_up()