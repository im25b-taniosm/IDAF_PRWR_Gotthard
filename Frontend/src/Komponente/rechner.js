// Inflationsrechner mit dem Faktor 12.1587
const factor = 12.1587
document.getElementById("inflation_button").addEventListener("click", ()=>{
    const amount = Number(document.getElementById("inflation_amount").value);
    const output = document.getElementById("inflation_result")
    if (!amount || amount <= 0) {
        output.textContent = "Bitte gib einen gültigen Betrag ein."
    }
    else {
        const today = Math.round (amount * factor)
        output.textContent = `${amount.toLocaleString('de-CH')} CHF von 1882 entsprechen heutzutage etwa ${today.toLocaleString('de-CH')} CHF.`
    }
    output.hidden = false
})

// Zeitersparnis pro Fahrt Zürich–Lugano durch den Basistunnel
const minutesSavedPerTrip = 40

document.getElementById("time_button").addEventListener("click", () => {
    const trips = Number(document.getElementById("trips_per_year").value)
    const output = document.getElementById("time_result")

    if (!trips || trips <= 0) {
        output.textContent = "Bitte gib eine gültige Anzahl Fahrten ein."
    } else {
        const totalMinutes = trips * minutesSavedPerTrip
        const hours = Math.floor(totalMinutes / 60)
        const minutes = totalMinutes % 60
        const tripsText = trips === 1 ? "1 Fahrt" : `${trips} Fahrten`
        const hoursText = hours === 1 ? "1 Stunde" : `${hours} Stunden`
        let timeText
        if (hours > 0 && minutes > 0) {
            timeText = `${hoursText} und ${minutes} Minuten`
        } else if (hours > 0) {
            timeText = hoursText
        } else {
            timeText = `${minutes} Minuten`
        }
        output.textContent = `Bei ${tripsText} pro Jahr sparst du mit dem Basistunnel ${timeText}.`
    }
    output.hidden = false
})

// CO2 pro Tonne und Kilometer: LKW 119 g, Güterzug 20 g (Quelle: Deutsche Bahn, Verkehrsträgervergleich 2025)
const co2Truck = 119
const co2Train = 20

// Länge der Gotthardbahn von Immensee bis Chiasso: 206 km (Quelle: Wikipedia – Gotthardbahn)
const distance = 206
document.getElementById("co2_button").addEventListener("click", () => {
    const tons = Number(document.getElementById("tons").value)
    const output = document.getElementById("co2_result")
    if (!tons || tons <= 0) {
        output.textContent = "Bitte gib eine gültige Frachtmenge ein."
    } else {
        const savedKg = Math.round(tons * distance * (co2Truck - co2Train) / 1000)
        output.textContent = `Für ${tons.toLocaleString('de-CH')} Tonnen über ${distance} km spart der Zug gegenüber dem LKW etwa ${savedKg.toLocaleString('de-CH')} kg CO₂.`    }
    output.hidden = false
})

// Mit Enter im Eingabefeld rechnen
document.querySelectorAll("input").forEach(input => {
    input.addEventListener("keydown", event => {
        if (event.key === "Enter") {
            input.closest("section").querySelector("button").click()
        }
    })
})