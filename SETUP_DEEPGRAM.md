# Deepgram Setup (Free 200 Hours/Month!)

## Step 1: Create Deepgram Account
1. Go to https://console.deepgram.com/signup
2. Sign up with email (very simple, no payment method needed for free tier)
3. Verify your email

## Step 2: Get API Key
1. After login, go to https://console.deepgram.com/
2. Click on "API Keys" in left sidebar
3. Click "Create a New API Key"
4. Give it a name (e.g., "voice-assistant")
5. Copy the API key (starts with something like `abc123...`)

## Step 3: Add to .env File
Open your `.env` file and add:
```
DEEPGRAM_API_KEY=your_api_key_here
```

## Step 4: Run Your Agent
```bash
python main.py start
```

## Free Tier Details
- **200 hours of transcription per month** (STT)
- **Text-to-Speech included**
- No credit card required
- Much easier than Google Cloud!
