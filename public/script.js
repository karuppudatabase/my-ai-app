* {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
}

body {
    background-color: #f0f2f5;
    display: flex;
    justify-content: center;
    align-items: center;
    height: 100dvh;
}

.chat-container {
    width: 100%;
    max-width: 750px;
    height: 100dvh;
    background: #ffffff;
    display: flex;
    flex-direction: column;
    overflow: hidden;
}

header {
    background: #1a73e8;
    color: white;
    padding: 14px 18px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-shrink: 0;
}

.clear-btn {
    background: rgba(255, 255, 255, 0.2);
    color: white;
    border: none;
    padding: 6px 12px;
    font-size: 14px;
    border-radius: 6px;
    cursor: pointer;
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
    background: #1a73e8;
    color: white;
    align-self: flex-end;
    border-bottom-right-radius: 2px;
    white-space: pre-wrap;
}

.ai-msg {
    background: #f1f3f4;
    color: #202124;
    align-self: flex-start;
    border-bottom-left-radius: 2px;
}

.error-msg {
    background: #fce8e6;
    color: #c5221f;
    align-self: flex-start;
    border: 1px solid #f6aea9;
}

.ai-msg pre {
    background: #1e1e1e;
    color: #f8f8f2;
    padding: 10px;
    border-radius: 6px;
    overflow-x: auto;
    margin: 8px 0;
    font-size: 13px;
}

.input-area {
    display: flex;
    padding: 12px;
    border-top: 1px solid #e0e0e0;
    gap: 8px;
    background: #fff;
    flex-shrink: 0;
}

input {
    flex: 1;
    padding: 12px;
    border: 1px solid #ccc;
    border-radius: 8px;
    font-size: 16px;
    outline: none;
}

button#send-btn {
    padding: 12px 20px;
    background: #1a73e8;
    color: white;
    border: none;
    border-radius: 8px;
    font-size: 16px;
    cursor: pointer;
}

button:disabled {
    background: #9aa0a6;
        }
