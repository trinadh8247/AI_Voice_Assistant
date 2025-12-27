import asyncio
from dotenv import load_dotenv

from livekit.agents import (
    AutoSubscribe,
    JobContext,
    WorkerOptions,
    cli,
    Agent,
    AgentSession,
)

from livekit.plugins import silero, openai, deepgram

load_dotenv()


async def entrypoint(ctx: JobContext):
    await ctx.connect(auto_subscribe=AutoSubscribe.AUDIO_ONLY)

    agent = Agent(
        vad=silero.VAD.load(),
        stt=deepgram.STT(),
        llm=openai.LLM(
            model="mistral",
            api_key="sk-test-key",  # Dummy key - actual calls go to Ollama
            base_url="http://localhost:11434/v1"  # Ollama endpoint
        ),
        tts=deepgram.TTS(),  # Deepgram Text-to-Speech
        instructions=(
            "You are a helpful voice assistant. "
            "Your interface with users will be voice. "
            "Use short, clear, and natural responses."
        ),
    )

    session = AgentSession()
    await session.start(agent, room=ctx.room)

    await session.say(
        "Hello! I am your voice assistant. How can I help you today?"
    )

if __name__ == "__main__":
    cli.run_app(
        WorkerOptions(entrypoint_fnc=entrypoint)
    )
