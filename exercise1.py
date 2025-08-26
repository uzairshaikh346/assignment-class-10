from agents import Agent , Runner , RunContextWrapper , trace
from pydantic import BaseModel 
from connection import config
import asyncio

class PersonType(BaseModel):
    Person: str

Patient = PersonType(
    Person="Patient"
)
MedicalStudent = PersonType(
    Person="Medical Student"
)
Doctor = PersonType(
    Person="Doctor"
)

def dynamicInstruction(ctx: RunContextWrapper[PersonType] , agent: Agent):
    if ctx.context.Person == "Patient":
        return "Use simple, non-technical language. Explain medical terms in everyday words. Be empathetic and reassuring."
    elif ctx.context.Person == "Medical Student":
        return "Use moderate medical terminology with explanations. Include learning opportunities."
    elif ctx.context.Person == "Doctor":
        return "Use full medical terminology, abbreviations, and clinical language. Be concise and professional."

agent = Agent(
    name="Medical Assistant",
    instructions=dynamicInstruction
)


async def main():
    with trace("dynamic instruction"):
        result = await Runner.run(
            agent, 
            "how flu affects the brain?",
            run_config=config,
            # context=Patient
            # context=MedicalStudent
            context=Doctor
        )
        print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())