from agents.portfolio_agent import PortfolioAgent

agent = PortfolioAgent()

print(agent.chat("show portfolio"))

print(agent.chat("show holdings"))

print(agent.chat("price of TCS"))

print(agent.chat("price of AAPL"))