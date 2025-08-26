from agents import Agent , Runner , RunContextWrapper , trace
from pydantic import BaseModel 
from connection import config
import asyncio

from exercise2 import Experience_fields



class travel_exp(BaseModel):
    trip_type: str
    traveler_profile: str

trip_One = travel_exp(
    trip_type="Adventure",
    traveler_profile="Solo"
)
trip_Two = travel_exp(
    trip_type="Cultural",
    traveler_profile="Family"
)
trip_Three = travel_exp(
    trip_type="Business",
    traveler_profile="Executive"
)

def dynamicInstruction(ctx: RunContextWrapper[travel_exp] , agent: Agent):
    if ctx.context.trip_type == "Adventure" and ctx.context.traveler_profile == "Solo":
        return "Suggest exciting activities, focus on safety tips, recommend social hostels and group tours for meeting people."
    elif ctx.context.trip_type == "Cultural" and ctx.context.traveler_profile == "Family":
        return "Focus on educational attractions, kid-friendly museums, interactive experiences, family accommodations."
    elif ctx.context.trip_type == "Business" and ctx.context.traveler_profile == "Executive":
        return "Emphasize efficiency, airport proximity, business centers, reliable wifi, premium lounges."

agent = Agent(
    name="Travel Planning Assistant",
    instructions=dynamicInstruction
)


async def main():
    with trace("dynamic instruction"):
        result = await Runner.run(
            agent, 
            "I want a trip from karachi to murree",
            run_config=config,
            # context=trip_One
            # context=trip_Two
            context=trip_Three
        )
        print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())