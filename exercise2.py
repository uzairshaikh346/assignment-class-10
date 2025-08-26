from agents import Agent , Runner , RunContextWrapper , trace
from pydantic import BaseModel 
from connection import config
import asyncio



class Experience_fields(BaseModel):
    seat_preference: str
    travel_experience: str

PersonOne = Experience_fields(
    seat_preference="Window",
    travel_experience="First-time"
)
PersonTwo = Experience_fields(
    seat_preference="Middle",
    travel_experience="Frequent"
)
PersonThree = Experience_fields(
    seat_preference="Any",
    travel_experience="Premium"
)

def dynamicInstruction(ctx: RunContextWrapper[Experience_fields] , agent: Agent):
    if ctx.context.seat_preference == "Window" and ctx.context.travel_experience == "First-time":
        return "Explain window benefits, mention scenic views, reassure about flight experience"
    elif ctx.context.seat_preference == "Middle" and ctx.context.travel_experience == "Frequent":
        return "Acknowledge the compromise, suggest strategies, offer alternatives"
    elif ctx.context.seat_preference == "Any" and ctx.context.travel_experience == "Premium":
        return "Highlight luxury options, upgrades, priority boarding"

agent = Agent(
    name="airline booking agent",
    instructions=dynamicInstruction
)


async def main():
    with trace("dynamic instruction"):
        result = await Runner.run(
            agent, 
            "I want to book a seat",
            run_config=config,
            # context=PersonOne
            # context=PersonTwo
            context=PersonThree
        )
        print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())