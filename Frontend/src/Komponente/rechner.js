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