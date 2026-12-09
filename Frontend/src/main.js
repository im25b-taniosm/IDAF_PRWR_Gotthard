import { HistorischeDatenHolen } from "./Api/ApiElement.js";
import { WebSocketConnection } from "./Api/api.js";
async function set_up(){
    const ws = await WebSocketConnection.construct('http://127.0.0.1:8000/MongoDB')
    Array.from(document.getElementsByTagName('historischedaten')).forEach(async element => {
        const tab = element.getAttribute("tab");
        const section = element.getAttribute("section");
        const ids = JSON.parse(element.getAttribute("ids"));
        const additional_funcs = [...JSON.parse(element.getAttribute("additional_funcs") ?? "[]"), {'func_name':'to_list','params':{}}];
        const data = await HistorischeDatenHolen(ws,tab,section,ids,additional_funcs);
        element.replaceWith(document.createTextNode(String(data)));
    });

    Array.from(document.getElementsByTagName('rawhistorischedaten')).forEach(async element => {
        const tab = element.getAttribute("tab");
        const section = element.getAttribute("section");
        const ids = JSON.parse(element.getAttribute("ids"));
        const additional_funcs = JSON.parse(element.getAttribute("additional_funcs"))
        const data = await HistorischeDatenHolen(ws,tab,section,ids,additional_funcs);
        element.replaceWith(document.createTextNode(data));
    });

}

set_up()