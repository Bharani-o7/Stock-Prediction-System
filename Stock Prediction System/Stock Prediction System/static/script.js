document.getElementById("predictForm").addEventListener("submit", async function (e) {
  e.preventDefault();

  const ticker = document.getElementById("ticker").value.trim().toUpperCase();
  const resultDiv = document.getElementById("result");
  resultDiv.innerHTML = "Loading...";

  try {
    const response = await fetch("/predict", {
      method: "POST",
      headers: { "Content-Type": "application/x-www-form-urlencoded" },
      body: `ticker=${ticker}`,
    });

    const data = await response.json();

    if (response.ok) {
      const sign = data.percent >= 0 ? "+" : "";
      resultDiv.innerHTML = `📌 Predicted Price: $${data.price}<br>📊 Change: ${sign}${data.percent}%`;
    } else {
      resultDiv.innerHTML = `⚠️ ${data.error}`;
    }
  } catch (err) {
    resultDiv.innerHTML = "❌ Error occurred while fetching prediction.";
  }
});
