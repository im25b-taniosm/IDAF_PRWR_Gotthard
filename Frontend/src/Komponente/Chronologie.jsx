import {useState} from 'react'

const events = [
    {
        year: 1848,
        short_info: "Bundesstaat Schweiz",
        title: "Gründung des modernen Bundesstaates",
        text: "Die Schweiz erhält eine neue Bundesverfassung und wird zum modernen Bundesstaat. Damit entsteht der politische Rahmen, in dem später grosse Verkehrsprojekte wie die Gotthardbahn entschieden werden.",
        source: "Wikipedia – Bundesverfassung der Schweizerischen Eidgenossenschaft"
    },
    {
        year: 1869,
        short_info: "Gotthardvertrag",
        title: "Der Gotthardvertrag",
        text: "1869 schliesst die Schweiz mit dem Königreich Italien einen Vertrag über den Bau einer Eisenbahn durch den Gotthard. 1871 kommt das Deutsche Reich dazu. Italien beteiligt sich mit 55 Millionen Franken am Kapital der privaten Gotthardbahn-Gesellschaft, Deutschland mit 30 Millionen.",
        source: "Wikipedia – Gotthardbahn"
    },
    {
        year: 1872,
        short_info: "Baubeginn",
        title: "Baubeginn des Gotthardtunnels",
        text: "Am 13. September 1872 beginnen die Arbeiten auf der Südseite bei Airolo, am 24. Oktober folgt die Nordseite bei Göschenen. Die Bauleitung hat der Genfer Unternehmer Louis Favre. Von beiden Seiten aus graben sich die Arbeiter aufeinander zu.",
        source: "Wikipedia – Gotthardtunnel"
    },
    {
        year: 1875,
        short_info: "Arbeiterstreik",
        title: "Streik in Göschenen",
        text: "Am 27. Juli 1875 legen die Mineure die Arbeit nieder, blockieren den Tunneleingang und fordern einen Franken mehr Lohn pro Tag. Eine eilig aufgebotene Polizeitruppe aus Altdorf schiesst in die Menge. Vier italienische Arbeiter sterben, mehrere werden schwer verletzt. Danach verlassen rund 80 Arbeiter die Baustelle.",
        source: "Wikipedia – Gotthardtunnel"
    },
    {
        year: 1879,
        short_info: "Louis Favre stirbt",
        title: "Tod von Louis Favre",
        text: "Am 19. Juli 1879 bricht Louis Favre bei einer Inspektion im Tunnel zusammen und stirbt mit 53 Jahren an Herzversagen. Den Durchschlag erlebt er nicht mehr. Die Arbeiten gehen ohne ihn weiter.",
        source: "Wikipedia – Gotthardtunnel"
    },
    {
        year: 1880,
        short_info: "Historischer Durchschlag",
        title: "Der Durchschlag",
        text: "Am Abend des 28. Februar 1880 bricht ein Vorbohrer durch die letzte Felswand. Am 29. Februar kurz nach 11 Uhr folgt der offizielle Durchschlag: Die Arbeiter aus Nord und Süd treffen sich im Innern des Berges.",
        source: "Wikipedia – Gotthardtunnel"
    },
    {
        year: 1882,
        short_info: "Eröffnung 1. Juni 1882",
        title: "Eröffnung der Gotthardbahn",
        text: "Ab dem 1. Januar 1882 fahren erste Züge provisorisch zwischen Göschenen und Airolo. Am 1. Juni 1882 folgt die offizielle Eröffnung der ganzen Strecke von Immensee bis Chiasso. Der rund 15 Kilometer lange Tunnel ist damals der längste Eisenbahntunnel der Welt. Beim Bau kamen 199 Arbeiter ums Leben.",
        source: "Wikipedia – Gotthardtunnel"
    },
    {
        year: 1980,
        short_info: "Strassentunnel eröffnet",
        title: "Eröffnung des Gotthard-Strassentunnels",
        text: "Am 5. September 1980 eröffnet Bundesrat Hans Hürlimann den Gotthard-Strassentunnel. Nach rund zehn Jahren Bauzeit verbindet der 16,9 Kilometer lange Tunnel Göschenen und Airolo das ganze Jahr auch auf der Strasse. Er ist bis heute der längste Strassentunnel der Alpen.",
        source: "Wikipedia – Gotthard-Strassentunnel"
    },
    {
        year: 1999,
        short_info: "Baubeginn Basistunnel",
        title: "Baubeginn des Gotthard-Basistunnels",
        text: "Am 4. Februar 1999 erfolgt die erste Sprengung im Hauptstollen des Gotthard-Basistunnels, am 4. November 1999 der offizielle Anstich. Der neue Tunnel soll tief unter dem alten hindurchführen und die Fahrt durch die Alpen deutlich verkürzen.",
        source: "Wikipedia – Gotthard-Basistunnel"
    },
    {
        year: 2016,
        short_info: "Basistunnel eröffnet - Weltrekord",
        title: "Eröffnung des Gotthard-Basistunnels",
        text: "Am 1. Juni 2016 wird der Gotthard-Basistunnel feierlich eröffnet, ab dem 11. Dezember 2016 fahren die Personenzüge regulär. Mit 57 Kilometern ist er der längste Eisenbahntunnel der Welt. Sein höchster Punkt liegt nur auf 549 Metern über Meer. Gekostet hat er 12,2 Milliarden Franken.",
        source: "Wikipedia – Gotthard-Basistunnel"
    }]
export default function Chronologie(){
    const [active_year, setactive_year] = useState(1848)
    const active = events.find(e => e.year === active_year)
    return(
        <>
            <section>
                <h2>Zeitstrahl</h2>
                <div>
                    {events.map(e => (
                        <a
                            key={e.year}
                            className={e.year === active_year ? 'inside_timeline' : 'timeline'}
                            href="#"
                            onClick={ev => {ev.preventDefault(); setactive_year(e.year)}}
                        >
                            <h2>{e.year}</h2>
                            <p>{e.short_info}</p>
                        </a>
                    ))}
                </div>
            </section>
            <section>
                <h2 className="chapter_title">{active.title}</h2>
                <p className="chapter_info">{active.text}</p>
                <p className="source">Quelle: {active.source}</p>
            </section>
        </>
    )}