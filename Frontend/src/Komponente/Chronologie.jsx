import { useState } from 'react'

const ereignisse = [
    {
        year: 1848,
        short_info: "Bundesstaat Schweiz",
        title: "Gründung des modernen Bundesstaates",
        text: "Die Schweiz erhält eine neue Bundesverfassung und wird zum modernen Bundesstaat. Mit der politischen Einigung wächst auch der Wunsch nach einer nationalen Eisenbahnverbindung durch die Alpen. Die Gotthardbahn-Idee beginnt Gestalt anzunehmen.",
        source: "Wikipedia – Schweizerische Bundesverfassung (1848)"
    },
    {
        year: 1869,
        short_info: "Gotthardvertrag",
        title: "Der Gotthardvertrag",
        text: "Die Schweiz, das Deutsche Reich und Italien unterzeichnen einen Staatsvertrag zur Finanzierung einer Eisenbahn durch den Gotthard. Die Länder verpflichten sich zur Zahlung von Subventionen. Damit ist die politische und finanzielle Grundlage für das Grossprojekt gelegt.",
        source: "Wikipedia – Gotthardbahn"
    },
    {
        year: 1872,
        short_info: "Baubeginn",
        title: "Baubeginn des Gotthardtunnels",
        text: "Am 13. September 1872 beginnen die Bauarbeiten am Gotthardtunnel unter der Leitung des Unternehmers Louis Favre. Rund 2'500 Arbeiter starten gleichzeitig auf der Nord- und Südseite mit dem Vortrieb. Die Arbeitsbedingungen sind extrem: Hitze, Staub und enge Stollen prägen den Alltag der Mineure.",
        source: "Wikipedia – Gotthardtunnel"
    },
    {
        year: 1876,
        short_info: "Arbeiterstreik",
        title: "Streik der Tunnelarbeiter",
        text: "Die Arbeiter streiken gegen die unmenschlichen Bedingungen im Tunnel. Lange Schichten, niedrige Löhne und gefährliche Arbeit führen zum Aufstand. Das Militär wird eingesetzt, um den Streik niederzuschlagen. Trotzdem bleibt das Ereignis ein wichtiger Moment in der Geschichte der Arbeiterbewegung.",
        source: "Wikipedia – Gotthardtunnel"
    },
    {
        year: 1879,
        short_info: "Louis Favre stirbt",
        title: "Tod von Louis Favre",
        text: "Der Unternehmer Louis Favre stirbt am 19. Juli 1879 im Tunnel an einem Herzanfall. Er erlebt die Fertigstellung des Projekts nicht mehr. Die Bauarbeiten werden unter neuer Leitung fortgesetzt. Favre hatte das Risiko des Projekts persönlich getragen und war durch die ständigen Probleme enorm belastet.",
        source: "Wikipedia – Louis Favre"
    },
    {
        year: 1880,
        short_info: "Historischer Durchschlag",
        title: "Der Durchschlag",
        text: "Am 29. Februar 1880 treffen die beiden Vortriebsmannschaften aus Nord und Süd im Innern des Berges aufeinander. Der historische Durchschlag zeigt, dass die damalige Ingenieurskunst selbst ohne GPS und Computer auf wenige Zentimeter genau arbeiten konnte. Ein Meilenstein der Baugeschichte.",
        source: "Wikipedia – Gotthardtunnel"
    },
    {
        year: 1882,
        short_info: "Eröffnung 1. Juni 1882",
        title: "Eröffnung des Gotthardtunnels",
        text: "Am 1. Juni 1882 wird der Gotthardtunnel feierlich eröffnet. Mit einer Länge von 15 Kilometern ist er zum Zeitpunkt der Eröffnung der längste Eisenbahntunnel der Welt. Rund 5'500 Arbeiter haben an dem Projekt mitgearbeitet, etwa 177 kamen dabei ums Leben.",
        source: "Wikipedia – Gotthardtunnel"
    },
    {
        year: 1980,
        short_info: "Strassentunnel eröffnet",
        title: "Eröffnung des Gotthard-Strassentunnels",
        text: "Am 5. September 1980 wird der Gotthard-Strassentunnel für den Verkehr freigegeben. Mit 16,9 Kilometern ist er damals der längste Strassentunnel der Welt. Er entlastet den Gotthard-Pass und ermöglicht eine ganzjährige Verbindung zwischen der Nord- und Südschweiz auf der Strasse.",
        source: "Wikipedia – Gotthard-Strassentunnel"
    },
    {
        year: 2003,
        short_info: "Baubeginn Basistunnel",
        title: "Vollbetrieb der Bauarbeiten am Gotthard-Basistunnel",
        text: "Die Bauarbeiten am Gotthard-Basistunnel laufen auf Hochtouren. Das Projekt ist Teil der Neuen Eisenbahn-Alpentransversale (NEAT), die 1992 vom Schweizer Stimmvolk angenommen wurde. Der Basistunnel soll den Bahnverkehr durch die Alpen grundlegend beschleunigen und die Kapazitäten für den Güterverkehr massiv erhöhen.",
        source: "Wikipedia – Gotthard-Basistunnel"
    },
    {
        year: 2016,
        short_info: "Basistunnel eröffnet - Weltrekord",
        title: "Eröffnung des Gotthard-Basistunnels",
        text: "Am 1. Juni 2016 wird der Gotthard-Basistunnel eröffnet. Mit 57,1 Kilometern Länge ist er der längste Eisenbahntunnel der Welt und unterbietet damit den bisherigen Rekordhalter, den Seikan-Tunnel in Japan. Der Tunnel liegt auf 550 Metern über Meer und ersetzt die alte Bergstrecke, die bis zu 1'151 Meter hoch liegt.",
        source: "Wikipedia – Gotthard-Basistunnel"
    }]

export default function Chronologie() {
    const [active_year, setactive_year] = useState(1848)
    const aktiv = ereignisse.find(e => e.year === active_year)

    return (
        <>
            <section>
                <h2>Zeitstrahl</h2>
                <div>
                    {ereignisse.map(e => (
                        <a
                            key={e.year}
                            className={e.year === active_year ? 'inside_timeline' : 'timeline'}
                            href="#"
                            onClick={ev => { ev.preventDefault(); setactive_year(e.year) }}
                        >
                            <h2>{e.year}</h2>
                            <p>{e.short_info}</p>
                        </a>
                    ))}
                </div>
            </section>
            <section>
                <h2 className="chapter_title">{aktiv.title}</h2>
                <p className="chapter_info">{aktiv.text}</p>
                <p className="source">source: {aktiv.source}</p>
            </section>
        </>
    )}
