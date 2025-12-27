# AI Voice Assistant (LiveKit + Deepgram + Ollama)

Offline-friendly voice assistant using LiveKit for transport, Deepgram for STT/TTS (200h free), and Ollama (local Mistral) for LLM.

## Prerequisites
- Python 3.11+ and `pip`
- LiveKit cloud project (URL, API key, API secret)
- Ollama installed and model pulled: `ollama pull mistral`
- Deepgram account (free tier) and API key

## Setup
1) Clone or open this folder.
2) Create venv and install deps:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt  # if present
   # otherwise: pip install livekit-agents livekit-plugins-deepgram livekit-plugins-silero python-dotenv
   ```
3) Ensure Ollama is running (in another terminal):
   ```bash
   ollama serve
   # optionally warm up
   ollama run mistral
   ```
4) Create `.env` in project root (already present in your case) with:
   ```env
   LIVEKIT_URL=wss://your-domain.livekit.cloud
   LIVEKIT_API_KEY=your_key
   LIVEKIT_API_SECRET=your_secret
   DEEPGRAM_API_KEY=your_deepgram_key
   # Optional: OPENAI_API_KEY if you use other providers
   ```

## Run the worker
```bash
.venv\Scripts\activate
python main.py start
```
You should see "registered worker" in the logs.

## Test via LiveKit Agents Playground
1) Open https://agents-playground.livekit.io/
2) Enter your LiveKit URL, API key, API secret
3) Click Connect and allow microphone
4) Speak; you should hear responses.

## Troubleshooting
- **No replies / timeouts**: Make sure Ollama is running and responds: `curl http://localhost:11434/v1/models` and a chat completion test to `.../chat/completions`.
- **STT not working**: Verify `DEEPGRAM_API_KEY` in `.env` and restart.
- **Port conflicts (8081)**: Stop other processes using 8081 or change LiveKit worker port via env `PORT`.

## Files
- `main.py`: agent entrypoint
- `.env`: secrets/config
- `SETUP_DEEPGRAM.md`: Deepgram signup steps
