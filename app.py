from agent import run_agent

print("=== Online Store AI Agent ===")

while True:

    question = input("\nAsk: ")

    if question.lower() == "exit":
        break

    answer = run_agent(question)

    print("\nAgent:")
    print(answer)

from agent import detect_intent

print(detect_intent("Where is order ORD-1002?"))
print(detect_intent("Tell me about product P102"))
print(detect_intent("Show me shoes"))
print(detect_intent("Suggest a cheaper alternative"))