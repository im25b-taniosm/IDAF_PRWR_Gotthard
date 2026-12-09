# IDAF_PrWR_Gotthard
IDAF Projekt für PrWR

# Gotthardbahn 1882

Interaktive Website über den ersten Gotthard-Eisenbahntunnel (Bau 1872–1882). Schulprojekt im Fach PrWR (Facharbeit I&W, Schuljahr 2026/27) von Matthieu, Rafael und Ryan.

Die Seite erzählt die Geschichte der Gotthardbahn von der Gründung des Bundesstaates 1848 bis zur Eröffnung des Gotthard-Basistunnels 2016, mit Zeitstrahl, Kapiteln zu Bau und Auswirkungen und drei interaktiven Rechnern.

## Inhalt der Website

| Seite | Datei | Inhalt |
| --- | --- | --- |
| Start | `index.html` | Einstieg, Eckdaten (Baubeginn, Eröffnung, Länge, Baukosten, Arbeiter, Todesopfer), Kapitelübersicht |
| Chronologie | `chronologie.html` | Interaktiver Zeitstrahl mit den wichtigsten Ereignissen von 1848 bis 2016 |
| Der Bau | `bau.html` | Ausgangslage, Bautechnik, Arbeitsbedingungen, Durchschlag und Eröffnung |
| Perspektiven | `perspektiven.html` | Wirtschaftliche und gesellschaftliche Auswirkungen, Vergleich 1882 und heute, Bedeutung für die Schweiz |
| Rechner | `rechner.html` | Inflations-, Zeitersparnis- und CO₂-Rechner |
| Quellen | `quellen.html` | Quellen- und Bildnachweis |
| Impressum | `impressum.html` | Angaben zum Projekt, Haftungsausschluss, Datenschutz |

Alle Seiten liegen in `Frontend/`. Die Texte stehen direkt im HTML, die Website läuft deshalb ohne Backend.

## Technik

- **Frontend:** [Vite](https://vite.dev/) 6 als Multi-Page-Build, HTML und CSS, JavaScript für die Rechner, [React](https://react.dev/) 18 für den Zeitstrahl der Chronologie
- **Backend (optional):** Python 3.12 oder neuer, [FastAPI](https://fastapi.tiangolo.com/), [PyMongo](https://pymongo.readthedocs.io/), MongoDB, Kommunikation über WebSocket
- **Deployment:** GitHub Actions baut die Seite und lädt sie per FTP zu InfinityFree hoch
- **Schriften:** Inter und Source Serif 4 (Google Fonts)

## Projektstruktur

```text
.
├── .github/workflows/deploy.yml   Build und FTP-Deployment
├── Backend/
│   ├── main.py                    FastAPI-App mit WebSocket-Endpunkt /MongoDB
│   ├── setup.py                   Befüllt die MongoDB mit den Seitentexten
│   ├── setup.sh                   Windows-Skript: installieren, einrichten, starten (nutzt `py`)
│   ├── requirements.txt           Python-Abhängigkeiten
│   ├── websocket/websocket.py     Verarbeitung der JSON-Anfragen
│   └── db/
│       ├── db_manager.py          Verbindung zur MongoDB
│       └── collections/           CustomCollection und Typen der Dokumente
└── Frontend/
    ├── *.html                     Die sieben Seiten
    ├── Styles/                    basis.css, inhalt.css, rechner.css
    ├── img/                       Bilder (Nachweise siehe quellen.html)
    ├── public/.htaccess           Leitet HTTP auf HTTPS um
    ├── src/
    │   ├── main.jsx               Einstieg der React-Komponente für die Chronologie
    │   ├── main.js                Holt Texte per WebSocket aus der Datenbank
    │   ├── Api/                   WebSocket-Client (api.js, ApiElement.js)
    │   └── Komponente/            Chronologie.jsx, rechner.js
    ├── vite.config.js
    └── package.json
```

## Frontend starten

Voraussetzung: [Node.js](https://nodejs.org/) 20 (die gleiche Version nutzt die CI).

```bash
cd Frontend
npm install
npm run dev
```

Vite zeigt die Adresse im Terminal an, standardmässig `http://localhost:5173`.

| Befehl | Wirkung |
| --- | --- |
| `npm run dev` | Entwicklungsserver mit Hot Reload |
| `npm run build` | Produktions-Build nach `Frontend/dist/` |
| `npm run preview` | Den fertigen Build lokal ansehen |

Neue Seiten müssen zusätzlich in `Frontend/vite.config.js` unter `rollupOptions.input` eingetragen werden, sonst landen sie nicht im Build.

## Rechner

Die Berechnungen laufen komplett im Browser. Die Konstanten stehen in `Frontend/src/Komponente/rechner.js`.

| Rechner | Eingabe | Berechnung |
| --- | --- | --- |
| Inflation | Betrag in CHF (1882) | Betrag × 12,1587 (Konsumentenpreisindex 1882 bis 2025, Swisstoval der Universität Bern) |
| Zeitersparnis | Fahrten pro Jahr | Fahrten × 40 Minuten (Zürich–Lugano) |
| CO₂ | Fracht in Tonnen | Tonnen × 206 km × (119 g − 20 g) pro Tonnenkilometer, in kg (LKW gegenüber Güterzug, Deutsche Bahn, Verkehrsträgervergleich 2025) |

## Backend (optional)

Das Backend liefert Seitentexte aus einer MongoDB über einen WebSocket. Die Frontend-Seiten brauchen es aktuell nicht: In `Frontend/src/main.js` ist der Mechanismus vorbereitet, der Elemente wie `<historischedaten tab="…" section="…" ids='[…]'>` beim Laden durch den Text aus der Datenbank ersetzt. Keine der Seiten verwendet diese Elemente bisher. Nur `rechner.html` lädt `main.js` und versucht beim Öffnen, sich mit dem Backend zu verbinden. Ohne laufendes Backend erscheint dann eine Fehlermeldung in der Browser-Konsole, die Rechner funktionieren trotzdem.

### Voraussetzungen

- Python 3.12 oder neuer
- MongoDB, erreichbar unter `localhost:27017`

### Einrichten und starten

```bash
cd Backend
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt fastapi "uvicorn[standard]" rich
python setup.py                    # Datenbank befüllen
python main.py                     # Server starten
```

> **Hinweis:** `requirements.txt` enthält derzeit nur PyMongo. FastAPI, Uvicorn und Rich sind deshalb im Befehl oben zusätzlich aufgeführt. Wer sie in `requirements.txt` ergänzt, kann sie dort streichen. Auf macOS und Linux heisst der Python-Befehl meist `python3`.

Der Server läuft danach auf `http://127.0.0.1:8000`, der WebSocket-Endpunkt ist `ws://127.0.0.1:8000/MongoDB`.

`setup.py` löscht zuerst alle Dokumente in der Collection `tabs` und fügt die Seitentexte danach neu ein. Eigene Änderungen an den Daten in der Datenbank gehen dabei verloren.

### Datenbank

Datenbank `PrWR_Geschichtsdaten`, Collection `tabs`. Pro Seite gibt es ein Dokument mit Abschnitten (`sections`), die wiederum Felder (`fields`) enthalten. Der `text` eines Feldes ist ein String oder eine verschachtelte Liste weiterer Felder.

```json
{
  "tab": "start",
  "sections": [
    {
      "section": "eckdaten",
      "fields": [
        {
          "id": "baubeginn",
          "text": [
            { "id": "data_title", "text": "Baubeginn" },
            { "id": "data_info", "text": "13.09.1872" }
          ]
        }
      ]
    }
  ]
}
```

Host, Port und Datenbankname stehen in `Backend/main.py` und `Backend/setup.py`. Die Adresse des WebSockets steht in `Frontend/src/main.js`.

### WebSocket-Schnittstelle

Eine Anfrage ist eine Liste von Aufrufen. Der erste Aufruf läuft auf der angegebenen Collection, jeder weitere auf dem Resultat des vorherigen. Weil `find` einen Cursor zurückgibt, folgt typischerweise `to_list`.

```json
[
  {
    "func_name": "find",
    "collection_name": "tabs",
    "params": { "filter": { "tab": "start" }, "projection": { "_id": 0 } }
  },
  { "func_name": "to_list", "params": {} }
]
```

- Die Werte in `params` werden der Reihe nach als Argumente übergeben, die Schlüsselnamen dienen nur der Lesbarkeit.
- Erlaubt sind nur lesende Funktionen aus der Whitelist in `main.py`. Das Frontend nutzt `find` und `to_list`. Alles ausserhalb der Whitelist wird mit `Invalid function name given.` abgelehnt.
- Die Antwort ist JSON mit dem Schlüssel `result`. Bei einem Fehler enthält sie den Fehlertext, bei ungültigen Anfragen unter `error`.
- Einzelne Aufrufe als JSON-Objekt statt als Liste liefern derzeit einen Fehler, weil in `main.py` ein `await` fehlt. Anfragen deshalb immer als Liste senden.

## Deployment

Bei jedem Push auf `main` startet `.github/workflows/deploy.yml`:

1. Code holen und Node.js 20 einrichten
2. In `Frontend/` mit `npm ci` und `npm run build` bauen
3. `Frontend/dist/` per FTP nach `/htdocs/` auf InfinityFree hochladen

Dafür müssen im GitHub-Repository unter *Settings → Secrets and variables → Actions* diese Secrets gesetzt sein: `FTP_SERVER`, `FTP_USERNAME` und `FTP_PASSWORD`.

Das Backend wird nicht deployt. Die veröffentlichte Seite besteht nur aus dem Frontend.

## Quellen und Bildnachweis

Alle Quellen und Bildnachweise mit Lizenzen stehen auf der Seite [Quellen & Bildnachweis](Frontend/quellen.html) der Website.

## Autoren

Matthieu, Rafael und Ryan
