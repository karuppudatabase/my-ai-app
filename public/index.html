  <!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>My Pro AI Assistant</title>
    <script src="https://jsdelivr.net" defer></script>
    <style>
        :root {
            --bg-body: #f0f2f5;
            --bg-container: #ffffff;
            --bg-header: #1a73e8;
            --bg-ai: #f1f3f4;
            --text-ai: #202124;
            --bg-user: #1a73e8;
            --text-user: #ffffff;
            --border-color: #e0e0e0;
            --input-bg: #ffffff;
            --input-text: #202124;
        }
        body.dark {
            --bg-body: #121212;
            --bg-container: #1e1e1e;
            --bg-header: #262626;
            --bg-ai: #2c2c2c;
            --text-ai: #e8eaed;
            --bg-user: #2563eb;
            --text-user: #ffffff;
            --border-color: #333333;
            --input-bg: #2c2c2c;
            --input-text: #ffffff;
        }
        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
        }
        body {
            background-color: var(--bg-body);
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100dvh;
        }
        .chat-container {
            width: 100%;
            max-width: 780px;
            height: 100dvh;
            background: var(--bg-container);
            display: flex;
            flex-direction: column;
            overflow: hidden;
        }
        header {
            background: var(--bg-header);
            color: white;
            padding: 12px 14px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            gap: 8px;
            flex-shrink: 0;
        }
        .header-controls {
            display: flex;
            align-items: center;
            gap: 6px;
        }
        select, .top-btn {
            background: rgba(255, 255, 255, 0.2);
            color: white;
            border: none;
            padding: 6px 10px;
            font-size: 13px;
            border-radius: 6px;
            cursor: pointer;
            outline: none;
        }
        select option {
            background: #202124;
            color: white;
        }
        .chat-box {
            flex: 1;
            padding: 16px;
            overflow-y: auto;
            display: flex;
            flex-direction: column;
            gap: 12px;
        }
        .message {
            max-width: 85%;
            padding: 12px 15px;
            border-radius: 12px;
            line-height: 1.5;
            word-wrap: break-word;
        }
        .user-msg {
            background: var(--bg-user);
            color: var(--text-user);
            align-self: flex-end;
            border-bottom-right-radius: 2px;
            white-space: pre-wrap;
        }
        .user-msg img {
            max-width: 200px;
            border-radius: 8px;
            display: block;
            margin-bottom: 6px;
        }
        .ai-msg {
            background: var(--bg-ai);
            color: var(--text-ai);
            align-self: flex-start;
            border-bottom-left-radius: 2px;
        }
        .error-msg {
            background: #fce8e6;
            color: #c5221f;
            align-self: flex-start;
            border: 1px solid #f6aea9;
        }
        .ai-msg p { margin-bottom: 8px; }
        .ai-msg p:last-child { margin-bottom: 0; }
        .ai-msg ul, .ai-msg ol { margin-left: 20px; margin-bottom: 8px; }
        .ai-msg pre {
            background: #111;
            color: #f8f8f2;
            padding: 10px;
            border-radius: 6px;
            overflow-x: auto;
            margin: 8px 0;
            font-size: 13px;
        }
        #image-preview-bar {
            display: none;
            padding: 8px 14px;
            background: var(--bg-ai);
            border-top: 1px solid var(--border-color);
            align-items: center;
            justify-content: space-between;
            font-size: 13px;
            color: var(--text-ai);
        }
        #image-preview-bar img {
            height: 48px;
            border-radius: 6px;
            margin-right: 10px;
        }
        .input-area {
            display: flex;
            padding: 10px 8px;
            border-top: 1px solid var(--border-color);
            gap: 5px;
            background: var(--bg-container);
            align-items: center;
            flex-shrink: 0;
        }
        .icon-btn {
            background: var(--bg-ai);
            color: var(--text-ai);
            border: 1px solid var(--border-color);
            padding: 10px 10px;
            border-radius: 8px;
            font-size: 16px;
            cursor: pointer;
            display: inline-flex;
            align-items: center;
            justify-content: center;
            flex-shrink: 0;
        }
        .icon-btn.recording {
            background: #ea4335;
            color: white;
            border-color: #ea4335;
        }
        input[type="text"] {
            flex: 1;
            min-width: 0;
            padding: 11px 10px;
            border: 1px solid var(--border-color);
            background: var(--input-bg);
            color: var(--input-text);
            border-radius: 8px;
            font-size: 16px;
            outline: none;
        }
        button#send-btn {
            padding: 11px 14px;
            background: #1a73e8;
            color: white;
            border: none;
            border-radius: 8px;
            font-size: 15px;
            cursor: pointer;
            flex-shrink: 0;
        }
        button:disabled { background: #9aa0a6; }
    </style>
</head>
<body>
    <div class="chat-container">
        <header>
            <h3 style="font-size: 17px;">My AI</h3>
            <div class="header-controls">
                <select id="persona-select" title="AI Role">
                    <option value="You are a helpful, friendly AI assistant.">General AI</option>
                    <option value="You are an expert Python and web developer. Give clean, working code examples.">Coder</option>
                    <option value="You are a friendly bilingual assistant. Reply naturally in Tamil and Tanglish mixed with simple English.">Tamil / Tanglish</option>
                </select>
                <button id="theme-btn" class="top-btn" type="button" title="Dark/Light Mode">🌙</button>
                <button id="clear-btn" class="top-btn" type="button">New</button>
            </div>
        </header>

        <div id="chat-box" class="chat-box"></div>

        <div id="image-preview-bar">
            <div style="display:flex; align-items:center;">
                <img id="preview-thumb" src="" alt="Preview">
                <span id="preview-status">Photo attached</span>
            </div>
            <button id="remove-img-btn" type="button" style="background:none; border:none; color:#ea4335; font-weight:bold; cursor:pointer;">✕ Remove</button>
        </div>

        <div class="input-area">
            <!-- Direct Camera Input for Mobile -->
            <input type="file" id="camera-input" accept="image/*" capture="environment" style="display:none;">
            <button id="cam-btn" class="icon-btn" type="button" title="Open Camera">📷</button>

            <!-- Photo Gallery Input -->
            <input type="file" id="gallery-input" accept="image/*" style="display:none;">
            <button id="gal-btn" class="icon-btn" type="button" title="Choose from Gallery">🖼️</button>

            <!-- Voice Microphone -->
            <button id="mic-btn" class="icon-btn" type="button" title="Voice Input">🎤</button>

            <input type="text" id="user-input" placeholder="Ask or speak...">
            <button id="send-btn" type="button">Send</button>
        </div>
    </div>

    <script>
        const chatBox = document.getElementById("chat-box");
        const userInput = document.getElementById("user-input");
        const sendBtn = document.getElementById("send-btn");
        const clearBtn = document.getElementById("clear-btn");
        const themeBtn = document.getElementById("theme-btn");
        const personaSelect = document.getElementById("persona-select");

        const camBtn = document.getElementById("cam-btn");
        const cameraInput = document.getElementById("camera-input");
        const galBtn = document.getElementById("gal-btn");
        const galleryInput = document.getElementById("gallery-input");

        const previewBar = document.getElementById("image-preview-bar");
        const previewThumb = document.getElementById("preview-thumb");
        const previewStatus = document.getElementById("preview-status");
        const removeImgBtn = document.getElementById("remove-img-btn");
        const micBtn = document.getElementById("mic-btn");

        let selectedImageBase64 = null;
        let selectedImageMime = "image/jpeg";

        if (localStorage.getItem("my_ai_theme") === "dark") {
            document.body.classList.add("dark");
            themeBtn.textContent = "☀️";
        }
        themeBtn.addEventListener("click", () => {
            document.body.classList.toggle("dark");
            const isDark = document.body.classList.contains("dark");
            themeBtn.textContent = isDark ? "☀️" : "🌙";
            localStorage.setItem("my_ai_theme", isDark ? "dark" : "light");
        });

        let chatHistory = new Array();
        try {
            const saved = JSON.parse(localStorage.getItem("my_ai_history"));
            if (Array.isArray(saved)) chatHistory = saved;
        } catch (e) {
            chatHistory = new Array();
        }

        function renderMessage(text, type, imageSrc = null) {
         
    const msgDiv = document.createElement("div");
            msgDiv.classList.add("message");

            if (type === "user") {
                msgDiv.classList.add("user-msg");
                if (imageSrc) {
                    const img = document.createElement("img");
                    img.src = imageSrc;
                    msgDiv.appendChild(img);
                }
                const span = document.createElement("span");
                span.textContent = text;
                msgDiv.appendChild(span);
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
                    imageInput.addEventListener("change", (e) => {
            const file = e.target.files.item(0);
            if (!file) return;
            const reader = new FileReader();
            reader.onload = (event) => {
                const img = new Image();
                img.onload = () => {
                    const canvas = document.createElement("canvas");
                    const maxW = 800;
                    const scale = Math.min(1, maxW / img.width);
                    canvas.width = img.width * scale;
                    canvas.height = img.height * scale;
                    const ctx = canvas.getContext("2d");
                    ctx.drawImage(img, 0, 0, canvas.width, canvas.height);
                    const compressedDataUrl = canvas.toDataURL("image/jpeg", 0.8);
                    selectedImageBase64 = compressedDataUrl.split(",").pop();
                    selectedImageMime = "image/jpeg";
                    previewThumb.src = compressedDataUrl;
                    previewBar.style.display = "flex";
                };
                img.src = event.target.result;
            };
            reader.readAsDataURL(file);
        });

        removeImgBtn.addEventListener("click", () => {
            selectedImageBase64 = null;
            imageInput.value = "";
            previewBar.style.display = "none";
        });

        const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
        if (SpeechRecognition) {
            const recognition = new SpeechRecognition();
            recognition.continuous = false;
            recognition.interimResults = false;

            micBtn.addEventListener("click", () => {
                if (micBtn.classList.contains("recording")) {
                    recognition.stop();
                    return;
                }
                recognition.lang = personaSelect.value.includes("Tamil") ? "ta-IN" : "en-IN";
                micBtn.classList.add("recording");
                userInput.placeholder = "Listening...";
                try {
                    recognition.start();
                } catch (err) {
                    micBtn.classList.remove("recording");
                    userInput.placeholder = "Ask or speak...";
                }
            });

            recognition.onresult = (event) => {
                const transcript = event.results.item(0).item(0).transcript;
                userInput.value = (userInput.value ? userInput.value + " " : "") + transcript;
            };

            recognition.onend = () => {
                micBtn.classList.remove("recording");
                userInput.placeholder = "Ask or speak...";
            };

            recognition.onerror = (event) => {
                micBtn.classList.remove("recording");
                userInput.placeholder = "Ask or speak...";
                renderMessage("Mic error: " + event.error, "error");
            };
        }
            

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
    </script>
</body>
</html>
