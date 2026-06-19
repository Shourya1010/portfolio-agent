from agents.portfolio_agent import PortfolioAgent

agent = PortfolioAgent()

print(agent.chat("holdings"))
print(agent.chat("portfolio"))
print(agent.chat("price of TCS"))