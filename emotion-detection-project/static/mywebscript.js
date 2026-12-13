/* Send the entered text to the Flask emotion detector. */

document.getElementById("analyzeButton").addEventListener("click", async () => {
    const text = document.getElementById("textToAnalyze").value.trim();
    const result = document.getElementById("result");

    if (!text) {
        result.textContent = "Please enter some text before trying to detect emotions.";
        return;
    }

    result.textContent = "Analyzing...";

    try {
        const query = new URLSearchParams({ textToAnalyze: text });
        const response = await fetch(`/emotionDetector?${query.toString()}`);
        const message = await response.text();
        result.textContent = message;
    } catch (error) {
        result.textContent = "Unable to contact the application server.";
    }
});
