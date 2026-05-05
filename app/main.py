from agent import ask_phi3

topic = input("Enter research topic: ")

prompt = f"""
Research this topic and provide:
1. Summary
2. Key points
3. Future scope

Topic:
{topic}
"""

result = ask_phi3(prompt)

print("\n===== FINAL REPORT =====\n")
print(result)