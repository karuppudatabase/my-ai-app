const chatBox = document.getElementById("chat-box");
const userInput = document.getElementById("user-input");
const sendBtn = document.getElementById("send-btn");

let chatHistory = [];

function addMessage(text, isUser) {
    const msgDiv = document.createElement("div");
    msgDiv.classList.add("message", isUser ? "user-msg" : "ai-msg");
    msgDiv.textContent = text;
    chatBox.appendChild(msgDiv);
    chatBox.scrollTop = chatBox.scrollHeight;
}

async function sendMessage() {
    const text = userInput.value.trim();
    if (!text) return;

    // Display user message and update history
    addMessage(text, true);
    chatHistory.push({ role: "user", parts: [{ text: text }] });
    userInput.value = "";
    sendBtn.disabled = true;

    try {
        const response = await fetch("/api/chat", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ history: chatHistory })
        });

        const data = await response.json();

        if (data.error) {
            addMessage("Error: " + data.error, false);
        } else {
            addMessage(data.reply, false);
            chatHistory.push({ role: "model", parts: [{ text: data.reply }] });
        }
    } catch (error) {
        addMessage("Network error: Could not connect to server.", false);
    } finally {
        sendBtn.disabled = false;
        userInput.focus();
    }
}

sendBtn.addEventListener("click", sendMessage);
userInput.addEventListener("keypress", (e) => {
    if (e.key === "Enter") sendMessage();
});
