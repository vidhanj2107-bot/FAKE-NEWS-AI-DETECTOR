async function analyzeNews() {
    const input = document.getElementById('newsInput').value;
    const btn = document.getElementById('btn');
    const resultSection = document.getElementById('resultSection');
    const meter = document.getElementById('meter');
    const resultText = document.getElementById('resultText');
    const details = document.getElementById('details');

    if (input.trim().length < 10) {
        alert("Please paste a longer headline.");
        return;
    }

    btn.innerText = "Analyzing...";
    btn.disabled = true;
    resultSection.classList.remove('hidden');

    try {
        const response = await fetch('https://truthscanner-backend.onrender.com/predict', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ text: input })
        });

        const data = await response.json();
        
        // Update UI
        meter.style.width = data.confidence + "%";
        resultText.innerText = data.prediction === "FAKE" ? "High Risk Alert" : "Likely Credible";
        resultText.style.color = data.prediction === "FAKE" ? "#f87171" : "#4ade80";
        meter.style.backgroundColor = data.prediction === "FAKE" ? "#f87171" : "#4ade80";
        details.innerText = `AI Analysis: ${data.confidence}% confidence.`;

    } catch (error) {
        alert("Error connecting to backend.");
    } finally {
        btn.innerText = "Analyze Credibility";
        btn.disabled = false;
    }
}