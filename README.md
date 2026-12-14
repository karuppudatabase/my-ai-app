# my-ai-app
my-ai-app
# My Pro AI Assistant

A ChatGPT-style web assistant built with **Python (Flask)** and **HTML/CSS/JavaScript**, powered by the **Google Gemini API** and deployed serverlessly on **Vercel**.

## Features
- **Conversational Memory:** Maintains multi-turn chat context and saves conversation history locally in browser `localStorage`.
- **Voice-to-Text Input:** Built-in browser Speech Recognition (`🎤`) supporting both **English (`en-IN`)** and **Tamil (`ta-IN`)**.
- **Camera & Photo Upload:** Direct mobile camera capture (`📷`) and gallery upload (`🖼️`) with automatic client-side image compression for multimodal analysis.
- **Custom AI Roles:** Switch instantly between **General AI**, **Coder**, and **Tamil / Tanglish** assistant modes.
- **Rich Formatting & Dark Mode:** Renders Markdown (bold text, lists, and code blocks) with a toggleable Dark/Light theme (`🌙` / `☀️`).
- **Automatic Model Fallback:** Automatically falls back across active Gemini Flash models (`gemini-3.5-flash-lite`, `gemini-3.8-flash`, `gemini-4-hydrogen`) during peak demand.

## Project Structure
```text
my-ai-app/
├── api/
│   └── index.py          # Python Flask serverless backend (Gemini Interactions API)
├── public/
│   └── index.html        # Complete frontend UI (HTML, CSS, and JavaScript)
├── requirements.txt      # Python dependencies (flask, requests)
├── vercel.json           # Vercel routing configuration
└── README.md             # Project documentation
```

## Setup & Deployment (Vercel)

### 1. Prerequisites
- A free **Gemini API Key** (`AIzaSy...`) from Google Cloud Console / Google AI Studio with the **Generative Language API** enabled.
- A **GitHub** account and a **Vercel** account.

### 2. Environment Variables
In your **Vercel Project Dashboard**, go to **Settings > Environment Variables** and add:
- **Key:** `GEMINI_API_KEY`
- **Value:** `YOUR_GOOGLE_GEMINI_API_KEY`

### 3. Deploy
1. Push all files (`api/index.py`, `public/index.html`, `requirements.txt`, and `vercel.json`) to your GitHub repository.
2. Import the repository into Vercel and click **Deploy**.
3. Open your live `.vercel.app` URL on mobile or desktop to start chatting.

## Tech Stack
- **Backend:** Python 3.12, Flask, Requests
- **Frontend:** HTML5, CSS3, Vanilla JavaScript, Marked.js, Web Speech API
- **AI Engine:** Google Gemini API (`v1beta/interactions`)
- **Hosting:** Vercel Serverless Functions
- 
