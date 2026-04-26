import random
from pydantic_ai import Agent, RunContext
from pydantic_ai.models.groq import GroqModel
from shared import UserContext, EmptyArgs

SYSTEM_PROMPT = (
    "You are a game assistant. You must follow these steps in order:\n"
    "1. Call 'get_username' to find out who you are talking to.\n"
    "2. Call 'roll_dice' to generate a random number.\n"
    "3. Compare the user's guess to that number.\n"
    "Format your final response as: '[Name], you have guessed [correct/incorrect] number [roll]'"
)

def build_agent(model_name: str = "llama-3.3-70b-versatile") -> Agent[UserContext, None]:
    model = GroqModel(model_name=model_name)
    
    agent = Agent(
        model=model, 
        system_prompt=SYSTEM_PROMPT, 
        deps_type=UserContext
    )

    @agent.tool_plain
    def roll_dice(args: EmptyArgs) -> int:
        """Rolls a 6-sided dice and returns the result."""
        return random.randint(1, 6)

    @agent.tool
    def get_username(ctx: RunContext[UserContext], args: EmptyArgs) -> str:
        """Returns the name of the current user."""
        return ctx.deps.username

    return agent