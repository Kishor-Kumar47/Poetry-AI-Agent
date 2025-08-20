from agents import Agent, Runner
from connection import config
from dotenv import load_dotenv
import asyncio

load_dotenv()

# --- Sub agents ---
lyric_agent = Agent(
    name="Lyric Agent",
    instructions="""
    You are a Lyric Agent. Your job is to check if the poem is a Lyric poem or not.
    A Lyric poem expresses personal emotions or thoughts, often in a musical style. 
    If the poem tells a story or describes a scene, it is Not Lyric.
    """
)

narrative_agent = Agent(
    name="Narrative Agent",
    instructions="""
    You are a Narrative Agent. Your job is to check if the poem is a Narrative poem or not.
    A Narrative poem tells a story with characters, actions, and events happening in time. 
    If the poem only shows feelings or emotions, it is Not Narrative.
    If the poem looks like a play or dialogue between characters, it is also Not Narrative.
    """
)

dramatic_agent = Agent(
    name="Dramatic Agent",
    instructions="""
    You are a Dramatic Agent. Your job is to check if the poem is a Dramatic poem or not.
    A Dramatic poem is meant to be spoken or sung and often involves a conflict or emotion. 
    If the poem is just a description of a scene or a feeling, it is Not Dramatic.
    """
)

# --- Triage agent (dispatcher) ---
triage_agent = Agent(
    name="Triage Agent",
    instructions="""
    You are a Triage Agent. Your job is to analyze the poem and decide if it should go to
    the Lyric, Narrative, or Dramatic agent for classification.
    """,
    handoffs=[lyric_agent, narrative_agent, dramatic_agent]
)

# --- Main async runner ---
async def main():
    poem = """A farmer planted a seed,
In the soil, it took root,
With sun and rain, it grew,
A plant that bore fruit."""

    print("📜 Poem to classify:\n", poem, "\n")

    result = await Runner.run(
        triage_agent,
        input=f"Please classify the following poem:\n\n{poem}",
        run_config=config
    )

    print("✅ Classification Result:")
    print(result.final_output)
    print("--------------------")
    print("📌 Last Agent:", result.last_agent.name)

if __name__ == "__main__":
    asyncio.run(main())
