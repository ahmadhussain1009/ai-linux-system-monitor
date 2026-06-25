function updateDashboard() {

    fetch("/api/all")
        .then(res => res.json())
        .then(data => {

            // =========================
            // CPU / RAM / DISK
            // =========================
 
document.getElementById("cpu").innerText = data.cpu.percent.toFixed(1) + "%";
document.getElementById("ram").innerText = data.memory.percent.toFixed(1) + "%";
document.getElementById("disk").innerText = data.disk.percent.toFixed(1) + "%";
document.getElementById("temperature").innerText =
    data.temperature.current.toFixed(1) + "°C";

document.getElementById("upload").innerText =
    (data.network.bytes_sent / 1024 / 1024).toFixed(2) + " MB";

document.getElementById("download").innerText =
    (data.network.bytes_recv / 1024 / 1024).toFixed(2) + " MB";
document.getElementById("process-count").innerText =
    data.processes.length;

            // =========================
            // SYSTEM INFO
            // =========================
            document.getElementById("hostname").innerText = data.system.node;
            document.getElementById("os").innerText = data.system.system;
            document.getElementById("uptime").innerText = Math.floor(data.system.uptime_seconds) + " sec";
            document.getElementById("last_update").innerText = new Date(data.timestamp).toLocaleString();

            // =========================
            // OPTIONAL: STATUS COLOR LOGIC
            // =========================
            updateStatus("cpu", data.cpu.percent);
            updateStatus("ram", data.memory.percent);
            updateStatus("disk", data.disk.percent);

        })
        .catch(err => console.log("API Error:", err));
}


// =========================
// STATUS COLOR FUNCTION
// =========================
function updateStatus(type, value) {
    let statusEl = document.getElementById(type + "-status");
    let barEl = document.getElementById(type + "-bar");

    

    // Remove all state classes first
    statusEl.className = "badge";
    barEl.className = "bar-fill";

    // Remove inline styles
    statusEl.removeAttribute("style");
    barEl.removeAttribute("style");

    if (value < 60) {
        statusEl.classList.add("low");
        statusEl.innerText = "NORMAL";
        barEl.classList.add("low");
    } else if (value < 85) {
        statusEl.classList.add("moderate");
        statusEl.innerText = "HIGH";
        barEl.classList.add("moderate");
    } else {
        statusEl.classList.add("high");
        statusEl.innerText = "CRITICAL";
        barEl.classList.add("high");
    }
barEl.style.width = value + "%";

}


// =========================
// LIVE REFRESH
// =========================
setInterval(updateDashboard, 2000);
updateDashboard();
const themeToggle = document.getElementById("themeToggle");

themeToggle.addEventListener("click", () => {
    document.body.classList.toggle("light-theme");
});



document.getElementById("ask-ai").addEventListener("click", async function () {

    const input = document.getElementById("user-question");
    const question = input.value;

    if (!question) return;

    const chatBox = document.getElementById("chat-box");
    const typing = document.getElementById("typing");

    // show user message
    chatBox.innerHTML += `
        <div class="user">You: ${question}</div>
    `;

    input.value = "";

    // show AI thinking
    typing.style.display = "block";

    try {
        const response = await fetch("/api/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ question })
        });

        const data = await response.json();

        typing.style.display = "none";

        chatBox.innerHTML += `
            <div class="bot">AI: ${data.answer}</div>
        `;

        chatBox.scrollTop = chatBox.scrollHeight;

    } catch (error) {
        typing.style.display = "none";

        chatBox.innerHTML += `
            <div class="bot">Error: AI not responding</div>
        `;
    }
});
