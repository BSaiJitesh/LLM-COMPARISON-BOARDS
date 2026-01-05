async function compare() {
	const prompt = document.getElementById("prompt").value;
	try {
		const response = await fetch("http://127.0.0.1:8000/compare", {
			method: "POST",
			headers: { "Content-Type": "application/json" },
			body: JSON.stringify({ prompt: prompt })
		});
		const data = await response.json();
		document.getElementById("openai").innerText = data.openai || "";
		document.getElementById("claude").innerText = data.claude || "";
		document.getElementById("gemini").innerText = data.gemini || "";
	} catch (err) {
		console.error(err);
		alert("Request failed: " + (err.message || err));
	}
}