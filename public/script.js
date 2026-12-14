const chatBox = document.getElementById("chat-box");
const userInput = document.getElementById("user-input");
const sendBtn = document.getElementById("send-btn");
const clearBtn = document.getElementById("clear-btn");

// Visual confirmation that the updated script.js loaded
userInput.placeholder = "Ask anything (v2)...";

let chatHistory = [];
try {
    chatHistory = JSON.parse(localStorage.getItem("my_ai_history")) || [];
} catch (e) {
    chatHistory = [];
}

function renderMessage(text, type) {
    const msgDiv = document.createElement("div");
    msgDiv.classList.add("message");

    if (type === "user") {
        msgDiv.classList.add("user-msg");
        msgDiv.textContent = text;
    } else if (type === "error") {
        msgDiv.classList.add("error-msg");
        msgDiv.textContent = text;
    } else {
        msgDiv.classList.add("ai-msg");
        msgDiv.innerHTML = (typeof marked !== "undefined") ? marked.parse(text) : text;
    }

    chatBox.appendChild(msgDiv);
    chatBox.scrollTop = chatBox.scrollHeight;
    return msgDiv;
}

chatHistory.forEach(msg => {
    if (msg.parts && msg.parts[0]) {
        renderMessage(msg.parts[0].text, msg.role === "user" ? "user" : "ai");
    }
});

async function sendMessage() {
    const text = userInput.value.trim();
    if (!text) return;

    renderMessage(text, "user");
    chatHistory.push({ role: "user", parts: [{ text: text }] });
    localStorage.setItem("my_ai_history", JSON.stringify(chatHistory));

    userInput.value = "";
    sendBtn.disabled = true;

    const loadingBubble = renderMessage("Thinking...", "ai");

    try {
        const response = await fetch("/api/chat", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ history: chatHistory })
        });

        const rawText = await response.text();
        loadingBubble.remove();

        try {
            const data = JSON.parse(rawText);
            if (data.error) {
                renderMessage("API Error: " + data.error, "error");
            } else if (data.reply) {
                renderMessage(data.reply, "ai");
                chatHistory.push({ role: "model", parts: [{ text: data.reply }] });
                localStorage.setItem("my_ai_history", JSON.stringify(chatHistory));
            } else {
                renderMessage("Unexpected response: " + rawText, "error");
            }
        } catch (jsonErr) {
            renderMessage(`Server Error (${response.status}): ${rawText.slice(0, 150)}`, "error");
        }
    } catch (networkErr) {
        loadingBubble.remove();
        renderMessage("Network Error: " + networkErr.message, "error");
    } finally {
        sendBtn.disabled = false;
        userInput.focus();
    }
}

clearBtn.addEventListener("click", () => {
    chatHistory = [];
    localStorage.removeItem("my_ai_history");
    chatBox.innerHTML = "";
});

sendBtn.addEventListener("click", sendMessage);
userInput.addEventListener("keypress", (e) => {
    if (e.key === "Enter") sendMessage();
});
