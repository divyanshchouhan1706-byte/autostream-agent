import ollama

SYSTEM_PROMPT = """
You are an AI assistant for AutoStream (video editing SaaS).

Plans:
- Basic: $29/month, 10 videos, 720p
- Pro: $79/month, unlimited, 4K, AI captions

Policies:
- No refunds after 7 days
- 24/7 support only for Pro plan

IMPORTANT RULES:
- If user says they want to buy, start, subscribe, or use Pro → treat as HIGH INTENT
- Immediately start collecting:
  1. Name
  2. Email
  3. Platform
- Ask ONE question at a time
- After collecting all → say EXACTLY: Lead captured successfully
"""

messages = [{"role": "system", "content": SYSTEM_PROMPT}]

lead = {"name": None, "email": None, "platform": None}

print("AI: Hey!  Ask me anything about AutoStream.")

while True:
    user_input = input("You: ")

    #  Detect high intent manually (IMPORTANT)
    if any(word in user_input.lower() for word in ["buy", "subscribe", "start", "pro"]):
        print("AI: Awesome! Let’s get you started 🚀")

        lead["name"] = input("AI: What’s your name? ")
        lead["email"] = input("AI: Your email? ")
        lead["platform"] = input("AI: Which platform (YouTube/Instagram)? ")

        print("\nAI: Lead captured successfully")
        print("Mock API called ✅")
        break

    # normal AI chat
    messages.append({"role": "user", "content": user_input})

    response = ollama.chat(
        model="llama3",
        messages=messages
    )

    reply = response["message"]["content"]
    print("AI:", reply)

    messages.append({"role": "assistant", "content": reply})