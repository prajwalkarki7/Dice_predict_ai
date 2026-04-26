import dotenv
import os
from shared import UserContext
from agent import build_agent

dotenv.load_dotenv()

def main():
    if not os.getenv("GROQ_API_KEY"):
        print("Error: Set GROQ_API_KEY in your .env file.")
        return

    user_info = UserContext(username="Prajwal")
    
    print("--- Guess the Dice Roll (1-6) ---")
    user_guess = input("Enter your guess: ").strip()
    
    if not user_guess.isdigit() or not (1 <= int(user_guess) <= 6):
        print("Please enter a number between 1 and 6.")
        return

    agent = build_agent()
    print("\nAI is calculating...")

    try:
        result = agent.run_sync(
            f"My guess is {user_guess}", 
            deps=user_info
        )
        print(f"\nAI: {result.output}")
    except Exception as e:
        print(f"\n[Error]: {e}")

if __name__ == "__main__":
    main()