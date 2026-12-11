
from agent.agent import run_agent

print("================================")
print("       AI AGENT CHATBOT")
print("================================")
print("Type 'exit' to quit.")
print("Type 'clear' to reset conversation memory.")

# Store conversation history
chat_history = []

while True:

    user_question = input("\nYou: ").strip()

    if user_question.lower() == "exit":
        print("\nAI Agent: Goodbye!")
        break

    if user_question.lower() == "clear":
        chat_history.clear()
        print("\nAI Agent: Conversation memory cleared.")
        continue

    if not user_question:
        continue

    answer = run_agent(user_question, chat_history)

    print("\nAI Agent:", answer)
