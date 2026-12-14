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

        const rawText = await response.text();
        loadingBubble.remove();

        try {
            const data = JSON.parse(rawText);
            if (data.error) {
                renderMessage("**API Error:** " + data.error, false);
            } else {
                renderMessage(data.reply, false);
                chatHistory.push({ role: "model", parts: [{ text: data.reply }] });
                localStorage.setItem("my_ai_history", JSON.stringify(chatHistory));
            }
        } catch (parseErr) {
            renderMessage(`**Server Error (${response.status}):** ${rawText.slice(0, 150)}`, false);
        }
        
    } finally {
        sendBtn.disabled = false;
        userInput.focus();
    }
}

sendBtn.addEventListener("click", sendMessage);
userInput.addEventListener("keypress", (e) => {
    if (e.key === "Enter") sendMessage();
});
