import sys
from db.db_manager import Db_Manager
from db.collections.collection import CustomCollection
from db.collections.structures import TabDataStructure
from pymongo.errors import PyMongoError
import rich
db_manager = Db_Manager('PrWR_Geschichtsdaten',port='27017',host='localhost') 
try:
    db_manager.connection.admin.command('ping')
    rich.print('[green]Successfully established a connection to the MongoDB Server.')
except PyMongoError:
    rich.print('[red]No connection could be esablished please check if the connection parameters, (in Db_Manager), are correct and that your MongoDB server is running.')
    sys.exit(101)
    
tabs: CustomCollection[TabDataStructure] = db_manager.get_collection('tabs')
if tabs.count_documents({}) > 0:
    tabs.delete_many({})

tabs.insert_many([
    {'tab':'start','sections':[
        {'section':'head','fields':[
            {'id':'title','text':'Start - Gotthardbahn 1882'}
        ]},
        {'section':'1','fields':[
            {'id':'title','text':'Die Gotthardbahn 1882'},
            {'id':'text','text':'Ein Jahrhundertbauwerk, das die Schweiz und Europa für immer veränderte. Entdecke die Geschichte des ersten Gotthard-Eisenbahntunnels.'}
        ]},
        {'section':'eckdaten','fields':[
            {'id':'title','text':'<h2>Eckdaten</h2>'},
            {'id':'baubeginn','text':[
                {'id':'data_title','text':'Baubeginn'},
                {'id':'data_info','text':'13.09.1872'},
                {'id':'source','text':'https://de.wikipedia.org/wiki/Gotthardtunnel'}
            ]},
            {'id':'eröffnung','text':[
                {'id':'data_title','text':'Eröffnung'},
                {'id':'data_info','text':'01.06.1882'},
                {'id':'source','text':'https://de.wikipedia.org/wiki/Gotthardtunnel'}
            ]},
            {'id':'länge','text':[
                {'id':'data_title','text':'Länge'},
                {'id':'data_info','text':'15,0 km'},
                {'id':'source','text':'https://de.wikipedia.org/wiki/Gotthardtunnel'}
            ]},
            {'id':'baukosten','text':[
                {'id':'data_title','text':'Baukosten'},
                {'id':'data_info','text':'227 Mio. CHF'},
                {'id':'source','text':'https://de.wikipedia.org/wiki/Gotthardtunnel'}
            ]},
            {'id':'arbeiter','text':[
                {'id':'data_title','text':'Arbeiter'},
                {'id':'data_info','text':"ca. 5'500"},
                {'id':'source','text':'https://de.wikipedia.org/wiki/Gotthardtunnel'}
            ]},
            {'id':'todesopfer','text':[
                {'id':'data_title','text':'Todesopfer'},
                {'id':'data_info','text':"ca. 200"},
                {'id':'source','text':'https://de.wikipedia.org/wiki/Gotthardtunnel'}
            ]},
        ]},
        {'section':'Kapitel','fields':[
            {'id':'title','text':'Kapitel'},
            {'id':'chronologie','text':[
                {'id':'chapter_title','text':'Chronologie'},
                {'id':'chapter_info','text':'Die wichtigsten Ereignisse von 1848 bis 2016 im Überblick.'}
            ]},
            {'id':'bau','text':[
                {'id':'chapter_title','text':'Der Bau'},
                {'id':'chapter_info','text':'Wie der Tunnel gebaut wurde – Technik, Menschen und Herausforderungen.'}
            ]},
            {'id':'perspektiven','text':[
                {'id':'chapter_title','text':'Perspektiven'},
                {'id':'chapter_info','text':'Wirtschaftliche und gesellschaftliche Auswirkungen damals und heute.'}
            ]},
            {'id':'rechner','text':[
                {'id':'chapter_title','text':'Rechner'},
                {'id':'chapter_info','text':'Interaktive Berechnungen zu Inflation, Zeit und CO2.'}
            ]},
            {'id':'quellen','text':[
                {'id':'chapter_title','text':'Quellen'},
                {'id':'chapter_info','text':'Alle verwendeten Quellen und weiterführende Literatur.'}
            ]}
        ]},
        {'section':'footer','fields':[
            {'id':'title','text':'Gotthardbahn 1882'},
            {'id':'description','text':'Schulprojekt PrWR・Matthieu, Rafael, Ryan'},
            {'id':'quellen','text':'Quellen & Bildnachweis'},
            {'id':'impressum','text':'Impressum'}
        ]}
    ]},
    {'tab':'chronologie','sections':[
        {'section':'head','fields':[
            {'id':'title','text':'Chronologie - Gotthardbahn 1882'}
        ]},
        {'section':'main','fields':[
            {'id':'title','text':'Chronologie'},
            {'id':'description','text':'Die wichtigsten Eckdaten und Jahreszahlen in der Reihenfolge. Klicke auf einen Punkt im Zeitstrahl, um mehr zu erfahren.'},
        ]},
        {'section':'footer','fields':[
            {'id':'title','text':'Gotthardbahn 1882'},
            {'id':'description','text':'Schulprojekt PrWR・Matthieu, Rafael, Ryan'},
            {'id':'quellen','text':'Quellen & Bildnachweis'},
            {'id':'impressum','text':'Impressum'}
        ]}
    ]},
    {'tab':'bau','sections':[
        {'section':'head','fields':[
            {'id':'title','text':'Der Bau - Gotthardbahn 1882'}
        ]},
        {'section':'main','fields':[
            {'id':'title','text':'Der Bau des Tunnels'},
            {'id':'description','text':'Der Gotthard-Eisenbahntunnel war bei seiner Eröffnung 1882 der längste Eisenbahntunnel der Welt. '
            'Sein Bau dauerte fast zehn Jahre und kostete Hunderte von Menschenleben.'},
        ]},
        {'section':'ausgangslage','fields':[
            {'id':'section_title','text':'Ausgangslage'},
            {'id':'info_section','text':'Seit der Gründung des Bundesstaates 1848 war eine Alpenquerung per Bahn ein politisches Ziel der Schweiz. '
            'Der Gotthard galt als geeignetster Pass für eine Verbindung zwischen Deutschland und Italien.'
             '1869 unterzeichneten die Schweiz, Deutschland und Italien den Gotthardvertrag, der die Finanzierung und den Bau des Tunnels regelte. '
             'Das Projekt wurde dem Unternehmer Louis Favre aus Genf übertragen.'}
        ]},
        {'section':'bautechnik','fields':[
            {'id':'section_title','text':'Bautechnik'},
            {'id':'info_section','text':'Gebohrt wurde von beiden Seiten gleichzeitig – von Göschenen im Norden und Airolo im Süden. '
            'Zum Einsatz kamen erstmals pneumatische Bohrmaschinen, die mit Druckluft betrieben wurden.'},
            {'id':'figure_text','text':'Bauarbeiter im Tunnel, ca. 1880. Quelle: [Archiv / Lizenz]'},
            {'id':'list','text':[
                {'id':'laenge','text':'Länge: 15,0 km'},
                {'id':'tiefster_punkt','text':"Tiefster Punkt: 1'154 m ü. M."},
                {'id':'gebirgsdruck','text':'Gebirgsdruck: bis zu 450 m Fels über dem Tunnel'},
                {'id':'bohrgeschwindigkeit','text':'Bohrgeschwindigkeit: ca. 7–9 m pro Tag (je Seite)'}
            ]}
        ]},
        {'section':'arbeitsbedingungen','fields':[
            {'id':'title','text':'Arbeitsbedingungen'},
            {'id':'info_section','text':"Rund 5'500 Arbeiter, hauptsächlich Italiener, schufteten unter extremen Bedingungen. Hitze von bis zu 34 °C im Tunnel, schlechte Belüftung und gefährliche Sprengarbeiten forderten ihren Tribut. "
                "1876 kam es zum ersten grossen Streik: Die Arbeiter forderten bessere Löhne und kürzere Schichten. Das Militär schlug den Aufstand nieder – mehrere Arbeiter starben. "
                "Insgesamt kamen beim Bau rund 200 Menschen ums Leben, Tausende erkrankten an Staublunge (Silicose)."
            }
        ]},
        {'section':'durchschlag_und_eroeffnung','fields':[
            {'id':'title','text':'Durchschlag und Eröffnung'},
            {'id':'info_section','text':'Am 29. Februar 1880 trafen die Bohrungen aus Nord und Süd aufeinander – der historische Durchschlag. Die Abweichung betrug nur wenige Zentimeter, ein Meisterwerk der damaligen Vermessungstechnik.'
                'Louis Favre erlebte diesen Moment nicht mehr: Er starb 1879 im Tunnel an einem Herzinfarkt. Am 1. Juni 1882 wurde der Tunnel feierlich eröffnet.'
            },
            {'id':'eckdaten','text':[
                {'id':'title','text':'<h2>Eckdaten</h2>'},
                    {'id':'baubeginn','text':[
                        {'id':'data_title','text':'Baubeginn'},
                        {'id':'data_info','text':'13.09.1872'},
                        {'id':'source','text':'https://de.wikipedia.org/wiki/Gotthardtunnel'}
                    ]},
                    {'id':'eröffnung','text':[
                        {'id':'data_title','text':'Eröffnung'},
                        {'id':'data_info','text':'01.06.1882'},
                        {'id':'source','text':'https://de.wikipedia.org/wiki/Gotthardtunnel'}
                    ]},
                    {'id':'länge','text':[
                        {'id':'data_title','text':'Länge'},
                        {'id':'data_info','text':'15,0 km'},
                        {'id':'source','text':'https://de.wikipedia.org/wiki/Gotthardtunnel'}
                    ]},
                    {'id':'baukosten','text':[
                        {'id':'data_title','text':'Baukosten'},
                        {'id':'data_info','text':'227 Mio. CHF'},
                        {'id':'source','text':'https://de.wikipedia.org/wiki/Gotthardtunnel'}
                    ]},
                    {'id':'arbeiter','text':[
                        {'id':'data_title','text':'Arbeiter'},
                        {'id':'data_info','text':"ca. 5'500"},
                        {'id':'source','text':'https://de.wikipedia.org/wiki/Gotthardtunnel'}
                    ]},
                    {'id':'todesopfer','text':[
                        {'id':'data_title','text':'Todesopfer'},
                        {'id':'data_info','text':"ca. 200"},
                        {'id':'source','text':'https://de.wikipedia.org/wiki/Gotthardtunnel'}
                    ]},
            
        ]}]},
        {'section':'footer','fields':[
            {'id':'title','text':'Gotthardbahn 1882'},
            {'id':'description','text':'Schulprojekt PrWR・Matthieu, Rafael, Ryan'},
            {'id':'quellen','text':'Quellen & Bildnachweis'},
            {'id':'impressum','text':'Impressum'}
        ]}
        
    ]},
    {'tab':'perspektiven','sections':[
        {'section':'head','fields':[
            {'id':'title','text':'Perspektiven - Gotthardbahn 1882'}
        ]},
        {'section':'main','fields':[
            {'id':'title','text':'Perspektiven'},
            {'id':'description','text':'Der Gotthard-Tunnel veränderte nicht nur die Reisezeit – er veränderte die wirtschaftliche und politische Stellung der Schweiz in Europa.'},
        ]},
        {'section':'wirtschaftliche_auswirkungen','fields':[
            {'id':'title','text':'Wirtschaftliche Auswirkungen'},
            {'id':'info_section','text':'Mit der Eröffnung 1882 wurde die Schweiz zur zentralen Drehscheibe zwischen Nordeuropa und Italien. '
            'Güter und Personen konnten erstmals das ganze Jahr über die Alpen transportiert werden. Der Handel zwischen Deutschland und Italien nahm stark zu. Schweizer '
            'Industrie- und Exportbetriebe profitierten direkt von den günstigeren Transportkosten.'},
        ]},
        {'section':'gesellschaftliche_auswirkungen','fields':[
            {'id':'title','text':'Gesellschaftliche Auswirkungen'},
            {'id':'info_section','text':'Reisen durch die Alpen wurden für breite Bevölkerungsschichten erschwinglich. '
                'Der Tourismus im Tessin und in den Alpenregionen wuchs deutlich.'
                'Gleichzeitig zeigte der Bau die extremen sozialen Ungleichheiten der Zeit. Die mehrheitlich italienischen Arbeiter lebten und arbeiteten unter '
                'gefährlichen Bedingungen ohne nennenswerten rechtlichen Schutz.'
            }
        ]},
        {'section':'vergleich','fields':[
            {'id':'title','text':'Vergleich: 1882 und heute'},
            {'id':'table','text':[
                {'id':'head','text':[
                    {'id':'title_1','text':'Gotthard-Tunnel 1882'},
                    {'id':'title_2','text':'Gotthard-Basistunnel 2016'}
                ]},
                {'id':'data','text':[
                    {'id':'laenge','text':[
                        {'id':'title','text':'Länge'},
                        {'id':'value_1','text':'15,0 km'},
                        {'id':'value_2','text':'57,1 km'}
                    ]},
                    {'id':'bauzeit','text':[
                        {'id':'title','text':'Bauzeit'},
                        {'id':'value_1','text':'10 Jahre (1872–1882)'},
                        {'id':'value_2','text':'17 Jahre (1999–2016)'}
                    ]},
                    {'id':'baukosten','text':[
                        {'id':'title','text':'Baukosten'},
                        {'id':'value_1','text':'227 Mio. CHF'},
                        {'id':'value_2','text':'ca. 12,2 Mrd. CHF'}
                    ]},
                    {'id':'hoehe','text':[
                        {'id':'title','text':'Höhe'},
                        {'id':'value_1','text':"1'151 m ü. M."},
                        {'id':'value_2','text':'ca. 500 m ü. M.'}
                    ]},
                    {'id':'reisezeit','text':[
                        {'id':'title','text':'Reisezeit Zürich–Lugano'},
                        {'id':'value_1','text':'ca. 3,5 Stunden'},
                        {'id':'value_2','text':'ca. 2 Stunden'}
                    ]},
                    {'id':'todesopfer','text':[
                        {'id':'title','text':'Todesopfer (Bau)'},
                        {'id':'value_1','text':'ca. 200'},
                        {'id':'value_2','text':'9'}
                    ]},
                    {'id':'weltrekord','text':[
                        {'id':'title','text':'Weltrekord bei Eröffnung'},
                        {'id':'value_1','text':'Längster Tunnel der Welt'},
                        {'id':'value_2','text':'Längster Eisenbahntunnel der Welt'}
                    ]},
                ]}
            ]}
        ]},
        {'section':'bedeutung_fuer_die_schweiz','fields':[
            {'id':'title','text':'Bedeutung für die Schweiz'},
            {'id':'info_section','text':'Der Gotthardtunnel von 1882 war mehr als ein Bauprojekt – er war ein politisches Symbol. Die internationale Finanzierung durch '
                                        'Deutschland, Italien und die Schweiz zeigte, dass die kleinen Alpenrepublik eine Schlüsselrolle in Europa spielte. '
                                        'Heute gilt der Gotthard als nationales Identitätssymbol. Der Basistunnel von 2016 führt diese Tradition fort und verbindet die Schweiz '
                                        'noch enger mit Europa.'},
        ]},
        {'section':'footer','fields':[
            {'id':'title','text':'Gotthardbahn 1882'},
            {'id':'description','text':'Schulprojekt PrWR・Matthieu, Rafael, Ryan'},
            {'id':'quellen','text':'Quellen & Bildnachweis'},
            {'id':'impressum','text':'Impressum'}
        ]}
    ]},
    {'tab':'rechner','sections':[
        {'section':'head','fields':[
            {'id':'title','text':'Rechner - Gotthardbahn 1882'}
        ]},
        {'section':'main','fields':[
            {'id':'title','text':'Rechner'},
            {'id':'description','text':'Interaktive Berechnungen rund um den Gotthardtunnel – von Inflation bis CO2.'},
        ]},
        {'section':'inflationsrechner','fields':[
            {'id':'title','text':'Inflationsrechner'},
            {'id':'description','text':'Wie viel wären die Baukosten von 1882 heute wert?'}, 
        ]},
        {'section':'zeitersparnis_rechner','fields':[
            {'id':'title','text':'Zeitersparnis-Rechner'},
            {'id':'description','text':'Wie viel Zeit spart der Basistunnel 2016 gegenüber dem Tunnel von 1882?'}
        ]},
        {'section':'co2_rechner','fields':[
            {'id':'title','text':'CO2-Rechner'},
            {'id':'description','text':'Wie viel CO2 spart ein Zug gegenüber einem LKW auf der Gotthardstrecke?'}
        ]},
        {'section':'footer','fields':[
            {'id':'title','text':'Gotthardbahn 1882'},
            {'id':'description','text':'Schulprojekt PrWR・Matthieu, Rafael, Ryan'},
            {'id':'quellen','text':'Quellen & Bildnachweis'},
            {'id':'impressum','text':'Impressum'}
        ]}
    ]},
    {'tab':'quellen','sections':[
        {'section':'head','fields':[
            {'id':'title','text':'Quellen - Gotthardbahn 1882'}
        ]},
        {'section':'main','fields':[
            {'id':'title','text':'Quellen & Bildnachweis'},
            {'id':'description','text':'Alle verwendeten Quellen für diese Facharbeit.'}
        ]},
        {'section':'footer','fields':[
            {'id':'title','text':'Gotthardbahn 1882'},
            {'id':'description','text':'Schulprojekt PrWR・Matthieu, Rafael, Ryan'},
            {'id':'quellen','text':'Quellen & Bildnachweis'},
            {'id':'impressum','text':'Impressum'}
        ]},
        {'section':'online_quellen','fields':[
            {'id':'title','text':'Online-Quellen'},
            {'id':'wikipedia_gotthardtunnel','text':[
                {'id':'title','text':'Wikipedia – Gotthardtunnel.'},
                {'id':'quelle','text':'https://de.wikipedia.org/wiki/Gotthardtunnel'}
            ]},
            {'id':'wikipedia_gotthardbahn','text':[
                {'id':'title','text':'Wikipedia – Gotthardbahn.'},
                {'id':'quelle','text':'https://de.wikipedia.org/wiki/Gotthardbahn'}
            ]},
            {'id':'historisches_lexikon_der_schweiz_gotthardbahn','text':[
                {'id':'title','text':'Historisches Lexikon der Schweiz – Gotthardbahn.'},
                {'id':'quelle','text':'https://hls-dhs-dss.ch/de/articles/042006'}
            ]},
            {'id':'structurae_gotthardtunnel','text':[
                {'id':'title','text':'Structurae – Gotthardtunnel.'},
                {'id':'quelle','text':'https://structurae.net/de/bauwerke/gotthardtunnel'}
            ]}
        ]},
        {'section':'bildnachweise','fields':[
            {'id':'title','text':'Bildnachweis'},
            {'id':'titelbild_micha_humbel','text':[
                {'id':'title','text':'Titelbild: Micha Humbel via Unsplash.'},
                {'id':'quelle','text':'https://unsplash.com/photos/a-train-traveling-through-a-lush-green-forest-next-to-a-river-N7WPWfLDiMQ'},
                {'id':'quellen_text','text':'unsplash.com – Lizenz: Unsplash License'}
            ]}
        ]}
    ]},
])
rich.print('[green]The Database was successfully set up.')