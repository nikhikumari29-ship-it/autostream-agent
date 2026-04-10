from agent import AutoStreamAgent

def main():
    print("🚀 AutoStream AI Agent Started")

    agent = AutoStreamAgent()

    while True:
        user_input = input("\nYou: ")
        response = agent.handle_input(user_input)
        print("Agent:", response)

if __name__ == "__main__":
    main()