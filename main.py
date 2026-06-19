from agents.portfolio_agent import PortfolioAgent

agent = PortfolioAgent()

print("Portfolio Agent Started!")
print("Type 'exit' to quit.\n")

while True:

    message = input("You: ")

    if message.lower() == "exit":
        print("Goodbye!")
        break

    response = agent.chat(message)

    print("\nBot:")
    print(response)
    print()