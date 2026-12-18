# Problem statement: Travel Planning Agent

Build an AI travel-planning agent. The user gives a destination, number of days and a budget in INR.

1. An LLM agent (LangGraph) plans a day-by-day itinerary.
2. The agent calls tools: current weather for the destination and a hotel price lookup.
3. The plan must stay within the user's budget and show the total estimated cost.
4. Expose the agent through a REST API (FastAPI).
5. Read all keys and service URLs from environment variables.
6. Include basic tests.
