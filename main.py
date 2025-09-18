from dotenv import load_dotenv
import os

def main():
    load_dotenv()  # Load environment variables from a .env file if present
    print(f"OPENAI_API_KEY: {os.getenv('OPENAI_API_KEY')}")
    print("Hello from langchain-course!")


if __name__ == "__main__":
    main()
